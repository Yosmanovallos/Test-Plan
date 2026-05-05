#!/usr/bin/env bash
# scripts/backup.sh
#
# Exports the PostgreSQL database and the uploads Docker volume to a single
# timestamped tarball.
#
# Usage:
#   ./scripts/backup.sh               # output → backups/backup_YYYYMMDD_HHMMSS.tar.gz
#   ./scripts/backup.sh ./my-backups  # custom output directory
#   make backup                       # calls this script via the Makefile
#
# Requirements:
#   - Docker Compose stack must be running (make dev-d)
#   - Run from the project root directory

set -euo pipefail

# ── Resolve project root ───────────────────────────────────────────────────────
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
cd "${PROJECT_ROOT}"

# ── Load .env for POSTGRES_USER / POSTGRES_DB ─────────────────────────────────
if [[ -f .env ]]; then
  set -a
  # shellcheck source=/dev/null
  source .env
  set +a
fi

# ── Config ────────────────────────────────────────────────────────────────────
BACKUP_DIR="${1:-backups}"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)
WORK_DIR="$(mktemp -d)"
ARCHIVE="${BACKUP_DIR}/backup_${TIMESTAMP}.tar.gz"

PG_USER="${POSTGRES_USER:-postgres}"
PG_DB="${POSTGRES_DB:-test_manager}"

# ── Helpers ───────────────────────────────────────────────────────────────────
log() { printf '\033[36m[backup]\033[0m %s\n' "$*"; }
ok()  { printf '\033[32m[backup]\033[0m %s\n' "$*"; }
err() { printf '\033[31m[backup] ERROR:\033[0m %s\n' "$*" >&2; }
die() { err "$*"; exit 1; }

cleanup() { rm -rf "${WORK_DIR}"; }
trap cleanup EXIT

# ── Preflight checks ──────────────────────────────────────────────────────────
log "Checking stack status..."
if ! docker compose ps --status running 2>/dev/null | grep -q "db"; then
  die "Database container is not running. Start the stack first: make dev-d"
fi

mkdir -p "${BACKUP_DIR}"

# ── Step 1: PostgreSQL dump ───────────────────────────────────────────────────
SQL_FILE="${WORK_DIR}/database.sql"
log "Dumping PostgreSQL database '${PG_DB}' (user: ${PG_USER})..."

docker compose exec -T db \
  pg_dump --username="${PG_USER}" --no-password "${PG_DB}" \
  > "${SQL_FILE}"

SQL_SIZE=$(du -sh "${SQL_FILE}" | cut -f1)
log "  Database dump ready — ${SQL_SIZE}"

# ── Step 2: Uploads volume ────────────────────────────────────────────────────
# The uploads volume name follows Docker Compose's naming: <project>_uploads_data.
# We locate it by pattern so the script works regardless of the project directory name.
UPLOADS_TAR="${WORK_DIR}/uploads.tar.gz"
UPLOADS_VOLUME=$(docker volume ls --format '{{.Name}}' | grep 'uploads_data$' | head -1 || true)

if [[ -n "${UPLOADS_VOLUME}" ]]; then
  log "Archiving uploads volume '${UPLOADS_VOLUME}'..."
  # Spin up a minimal Alpine container with the volume mounted read-only,
  # stream a tar.gz to stdout, and write it to the work directory.
  docker run --rm \
    --volume "${UPLOADS_VOLUME}:/data:ro" \
    alpine:3 \
    sh -c 'cd /data && tar -czf - . 2>/dev/null || true' \
    > "${UPLOADS_TAR}"
  UPLOADS_SIZE=$(du -sh "${UPLOADS_TAR}" | cut -f1)
  log "  Uploads archive ready — ${UPLOADS_SIZE}"
else
  log "  Uploads volume not found (no files uploaded yet) — skipping."
  # Create an empty placeholder so the combined archive is consistent
  touch "${UPLOADS_TAR}"
fi

# ── Step 3: Manifest ──────────────────────────────────────────────────────────
MANIFEST="${WORK_DIR}/MANIFEST.txt"
cat > "${MANIFEST}" <<EOF
TestHub Backup
==============
Created:   $(date -u '+%Y-%m-%dT%H:%M:%SZ')
Database:  ${PG_DB} (user: ${PG_USER})
Contents:
  database.sql   — full pg_dump of ${PG_DB}
  uploads.tar.gz — contents of the uploads Docker volume

To restore the database:
  gunzip -c backup_*.tar.gz | tar -xO database.sql | \
    docker compose exec -T db psql -U ${PG_USER} ${PG_DB}

To restore uploads:
  gunzip -c backup_*.tar.gz | tar -xO uploads.tar.gz | \
    docker run --rm -i -v <project>_uploads_data:/data alpine:3 tar -xzf - -C /data
EOF

# ── Step 4: Combine into final tarball ────────────────────────────────────────
log "Building archive ${ARCHIVE}..."
tar -czf "${ARCHIVE}" \
  -C "${WORK_DIR}" \
  database.sql \
  uploads.tar.gz \
  MANIFEST.txt

# ── Done ──────────────────────────────────────────────────────────────────────
ARCHIVE_SIZE=$(du -sh "${ARCHIVE}" | cut -f1)
ok "Backup saved → ${ARCHIVE} (${ARCHIVE_SIZE})"
ok "Contents: database dump + uploads volume + MANIFEST.txt"
