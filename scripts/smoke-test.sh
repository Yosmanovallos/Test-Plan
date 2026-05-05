#!/usr/bin/env bash
# scripts/smoke-test.sh
#
# Starts the full Docker Compose stack, runs an end-to-end scenario against
# the live API and frontend, then tears the stack back down.
#
# Usage:
#   bash scripts/smoke-test.sh          # start → test → stop
#   bash scripts/smoke-test.sh --keep   # start → test (leave stack running)
#   make smoke-test                     # convenience wrapper
#
# Requirements:
#   - docker, docker compose
#   - curl
#   - python3 (optional — used for JSON parsing; falls back to grep/sed)
#
# Exit codes:
#   0  All checks passed
#   1  One or more checks failed (stack is still torn down)

set -uo pipefail

# ── Arguments ─────────────────────────────────────────────────────────────────
KEEP_STACK="${KEEP_STACK:-false}"
for arg in "$@"; do
  [[ "$arg" == "--keep" ]] && KEEP_STACK="true"
done

# ── Config ────────────────────────────────────────────────────────────────────
API_URL="http://localhost:8000"
FRONTEND_URL="http://localhost:3000"
DEMO_EMAIL="demo@example.com"
DEMO_PASSWORD="demo123"
MAX_WAIT=120          # seconds to wait for services to become healthy
SMOKE_PROJECT_KEY="SMK$(date +%s)"  # unique key per run to avoid collisions

# ── Counters ──────────────────────────────────────────────────────────────────
PASS=0
FAIL=0

# ── Helpers ───────────────────────────────────────────────────────────────────
C_RESET='\033[0m'
C_GREEN='\033[32m'
C_RED='\033[31m'
C_CYAN='\033[36m'
C_BOLD='\033[1m'

log()     { printf "${C_CYAN}[smoke]${C_RESET} %s\n" "$*"; }
section() { printf "\n${C_BOLD}── %s${C_RESET}\n" "$*"; }
pass()    { printf "  ${C_GREEN}✓${C_RESET} %s\n" "$*"; PASS=$((PASS + 1)); }
fail()    { printf "  ${C_RED}✗${C_RESET} %s\n" "$*" >&2; FAIL=$((FAIL + 1)); }

# Portable JSON field extractor — tries python3, falls back to grep/sed
json_get() {
  local field="$1" json="$2"
  if command -v python3 >/dev/null 2>&1; then
    printf '%s' "$json" \
      | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('${field}',''))" \
      2>/dev/null || true
  else
    printf '%s' "$json" \
      | grep -o "\"${field}\":\"[^\"]*\"" \
      | head -1 \
      | cut -d'"' -f4
  fi
}

# curl wrapper — returns body; sets CURL_STATUS to HTTP status code
http() {
  local method="$1"; shift
  CURL_STATUS=$(curl -s -o /tmp/smoke_body -w "%{http_code}" \
    -X "$method" "$@") || CURL_STATUS="000"
  cat /tmp/smoke_body
}

# ── Resolve project root ───────────────────────────────────────────────────────
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "${SCRIPT_DIR}/.."

# ── Track whether this script started the stack ───────────────────────────────
STARTED_STACK=false

teardown() {
  if [[ "${STARTED_STACK}" == "true" && "${KEEP_STACK}" != "true" ]]; then
    section "Tearing down stack"
    docker compose down --timeout 15 >/dev/null 2>&1 || true
    log "Stack stopped."
  elif [[ "${KEEP_STACK}" == "true" ]]; then
    log "Stack left running (--keep). Stop with: make down"
  fi
}
trap teardown EXIT

# ─────────────────────────────────────────────────────────────────────────────
section "1 · Starting the stack"
# ─────────────────────────────────────────────────────────────────────────────
if docker compose ps --status running 2>/dev/null | grep -q "backend"; then
  log "Stack is already running — skipping build."
else
  log "Building images and starting services (this may take a few minutes)..."
  docker compose up --build -d
  STARTED_STACK=true
fi

# ─────────────────────────────────────────────────────────────────────────────
section "2 · Waiting for services to be healthy"
# ─────────────────────────────────────────────────────────────────────────────
wait_for() {
  local name="$1" url="$2"
  local elapsed=0
  printf "  Waiting for %s " "$name"
  until curl -sf "$url" >/dev/null 2>&1; do
    sleep 3
    elapsed=$((elapsed + 3))
    printf "."
    if [[ $elapsed -ge $MAX_WAIT ]]; then
      printf " TIMED OUT after %ss\n" "$MAX_WAIT"
      return 1
    fi
  done
  printf " ready (%ss)\n" "$elapsed"
}

wait_for "backend"  "${API_URL}/health"
wait_for "frontend" "${FRONTEND_URL}"

# ─────────────────────────────────────────────────────────────────────────────
section "3 · Running migrations and seeding demo data"
# ─────────────────────────────────────────────────────────────────────────────
log "Applying migrations..."
docker compose run --rm --no-deps backend \
  alembic upgrade head 2>&1 | tail -3

log "Seeding demo data..."
docker compose run --rm --no-deps backend \
  python seed.py 2>&1 | tail -2

# ─────────────────────────────────────────────────────────────────────────────
section "4 · Smoke tests"
# ─────────────────────────────────────────────────────────────────────────────

## ── Health ──────────────────────────────────────────────────────────────────
body=$(http GET "${API_URL}/health")
[[ "$CURL_STATUS" == "200" ]] \
  && pass "GET /health → 200 OK" \
  || fail "GET /health → HTTP ${CURL_STATUS}"

body=$(http GET "${API_URL}/health/db")
[[ "$CURL_STATUS" == "200" ]] && echo "$body" | grep -q "connected" \
  && pass "GET /health/db → 200 connected" \
  || fail "GET /health/db → HTTP ${CURL_STATUS} (body: $body)"

## ── Auth: login ─────────────────────────────────────────────────────────────
body=$(http POST "${API_URL}/api/v1/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  --data-urlencode "username=${DEMO_EMAIL}" \
  --data-urlencode "password=${DEMO_PASSWORD}")

TOKEN=$(json_get "access_token" "$body")
if [[ -n "$TOKEN" ]]; then
  pass "POST /api/v1/auth/login → token received"
else
  fail "POST /api/v1/auth/login → no token (HTTP ${CURL_STATUS}; body: $body)"
fi

## ── Auth: me ────────────────────────────────────────────────────────────────
body=$(http GET "${API_URL}/api/v1/auth/me" \
  -H "Authorization: Bearer ${TOKEN:-invalid}")
[[ "$CURL_STATUS" == "200" ]] && echo "$body" | grep -q "email" \
  && pass "GET /api/v1/auth/me → user returned" \
  || fail "GET /api/v1/auth/me → HTTP ${CURL_STATUS}"

## ── Projects ────────────────────────────────────────────────────────────────
body=$(http POST "${API_URL}/api/v1/projects/" \
  -H "Authorization: Bearer ${TOKEN:-invalid}" \
  -H "Content-Type: application/json" \
  -d "{\"name\":\"Smoke Test Project\",\"key\":\"${SMOKE_PROJECT_KEY}\",\"description\":\"Created by smoke test\"}")

PROJECT_ID=$(json_get "id" "$body")
if [[ -n "$PROJECT_ID" ]]; then
  pass "POST /api/v1/projects/ → project created (id: ${PROJECT_ID:0:8}…)"
else
  fail "POST /api/v1/projects/ → HTTP ${CURL_STATUS} (body: $body)"
fi

body=$(http GET "${API_URL}/api/v1/projects/" \
  -H "Authorization: Bearer ${TOKEN:-invalid}")
echo "$body" | grep -q "${SMOKE_PROJECT_KEY}" \
  && pass "GET /api/v1/projects/ → new project present in list" \
  || fail "GET /api/v1/projects/ → project not found in list"

## ── Test plans ───────────────────────────────────────────────────────────────
if [[ -n "${PROJECT_ID:-}" ]]; then
  body=$(http POST "${API_URL}/api/v1/test-plans/" \
    -H "Authorization: Bearer ${TOKEN:-invalid}" \
    -H "Content-Type: application/json" \
    -d "{\"project_id\":\"${PROJECT_ID}\",\"name\":\"Smoke Plan\",\"description\":\"E2E test\"}")

  PLAN_ID=$(json_get "id" "$body")
  [[ -n "$PLAN_ID" ]] \
    && pass "POST /api/v1/test-plans/ → plan created (id: ${PLAN_ID:0:8}…)" \
    || fail "POST /api/v1/test-plans/ → HTTP ${CURL_STATUS} (body: $body)"
fi

## ── Test cases ───────────────────────────────────────────────────────────────
if [[ -n "${PLAN_ID:-}" ]]; then
  body=$(http POST "${API_URL}/api/v1/test-cases/" \
    -H "Authorization: Bearer ${TOKEN:-invalid}" \
    -H "Content-Type: application/json" \
    -d "{\"test_plan_id\":\"${PLAN_ID}\",\"title\":\"Smoke Test Case\",\"type\":\"manual\",\"priority\":\"medium\"}")

  CASE_ID=$(json_get "id" "$body")
  [[ -n "$CASE_ID" ]] \
    && pass "POST /api/v1/test-cases/ → test case created (id: ${CASE_ID:0:8}…)" \
    || fail "POST /api/v1/test-cases/ → HTTP ${CURL_STATUS} (body: $body)"
fi

## ── AI models catalog ────────────────────────────────────────────────────────
body=$(http GET "${API_URL}/api/v1/models/" \
  -H "Authorization: Bearer ${TOKEN:-invalid}")
[[ "$CURL_STATUS" == "200" ]] && echo "$body" | grep -q "openai" \
  && pass "GET /api/v1/models/ → catalog returned" \
  || fail "GET /api/v1/models/ → HTTP ${CURL_STATUS}"

## ── Frontend reachable ───────────────────────────────────────────────────────
body=$(http GET "${FRONTEND_URL}")
[[ "$CURL_STATUS" =~ ^[23] ]] \
  && pass "GET ${FRONTEND_URL} → HTTP ${CURL_STATUS} (frontend reachable)" \
  || fail "GET ${FRONTEND_URL} → HTTP ${CURL_STATUS} (frontend not reachable)"

# ─────────────────────────────────────────────────────────────────────────────
section "5 · Results"
# ─────────────────────────────────────────────────────────────────────────────
TOTAL=$((PASS + FAIL))
printf "\n  Passed : ${C_GREEN}%d${C_RESET}/%d\n" "$PASS"  "$TOTAL"
printf   "  Failed : ${C_RED}%d${C_RESET}/%d\n"   "$FAIL" "$TOTAL"

if [[ $FAIL -gt 0 ]]; then
  printf "\n${C_RED}${C_BOLD}SMOKE TEST FAILED.${C_RESET}"
  printf " Check the logs with: make logs\n\n"
  exit 1
else
  printf "\n${C_GREEN}${C_BOLD}SMOKE TEST PASSED.${C_RESET}\n\n"
fi
