# ──────────────────────────────────────────────────────────────────────────────
# Makefile — AI-Powered Test Management System
#
# Prerequisites: Docker, Docker Compose v2, make.
# On Windows: run inside Git Bash, WSL, or any POSIX shell.
# ──────────────────────────────────────────────────────────────────────────────

.DEFAULT_GOAL := help

COMPOSE      := docker compose
# `run --rm` starts a fresh container; db dependency is started automatically
# via the `depends_on: condition: service_healthy` in docker-compose.yml
BACKEND_RUN  := $(COMPOSE) run --rm backend
FRONTEND_DIR := frontend

# ── Help ──────────────────────────────────────────────────────────────────────

.PHONY: help
help: ## Show all available make targets
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
	  | sort \
	  | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2}'

# ── First-time setup ──────────────────────────────────────────────────────────

.PHONY: env
env: ## Create .env from .env.example (no-op if .env already exists)
	@test -f .env \
	  && echo ".env already exists — skipping." \
	  || (cp .env.example .env && echo "✓ .env created. Fill in your API keys before running make dev.")

.PHONY: setup
setup: env dev-d migrate seed ## Full first-time setup: env → build → start → migrate → seed
	@echo ""
	@echo "✓ Stack is up. Frontend → http://localhost:3000  Backend → http://localhost:8000"

# ── Development ───────────────────────────────────────────────────────────────

.PHONY: dev
dev: env ## Build images and start all services in the foreground (Ctrl+C to stop)
	$(COMPOSE) up --build

.PHONY: dev-d
dev-d: env ## Build images and start all services in the background
	$(COMPOSE) up --build -d

.PHONY: down
down: ## Stop and remove containers (named volumes are preserved)
	$(COMPOSE) down

.PHONY: down-v
down-v: ## Stop containers AND delete all named volumes  ⚠️  data loss!
	$(COMPOSE) down -v

.PHONY: restart
restart: ## Restart all services without rebuilding
	$(COMPOSE) restart

.PHONY: logs
logs: ## Follow logs from all services (Ctrl+C to exit)
	$(COMPOSE) logs -f

.PHONY: logs-backend
logs-backend: ## Follow backend logs only
	$(COMPOSE) logs -f backend

.PHONY: logs-frontend
logs-frontend: ## Follow frontend logs only
	$(COMPOSE) logs -f frontend

.PHONY: ps
ps: ## Show running containers and their health status
	$(COMPOSE) ps

# ── Database ──────────────────────────────────────────────────────────────────

.PHONY: migrate
migrate: ## Apply all pending Alembic migrations to the database
	$(BACKEND_RUN) alembic upgrade head

.PHONY: migrate-new
migrate-new: ## Generate a new migration  (usage: make migrate-new MSG="add users table")
	@test -n "$(MSG)" || (echo "ERROR: MSG is required. Usage: make migrate-new MSG=\"your message\"" && exit 1)
	$(BACKEND_RUN) alembic revision --autogenerate -m "$(MSG)"

.PHONY: migrate-down
migrate-down: ## Roll back the last applied migration
	$(BACKEND_RUN) alembic downgrade -1

.PHONY: migrate-history
migrate-history: ## Show migration history
	$(BACKEND_RUN) alembic history --verbose

.PHONY: seed
seed: ## Seed the database with demo data
	$(BACKEND_RUN) python seed.py

# ── Testing ───────────────────────────────────────────────────────────────────

.PHONY: test
test: test-backend test-frontend ## Run all tests (backend pytest + frontend tsc)

.PHONY: test-backend
test-backend: ## Run backend pytest suite inside Docker
	$(BACKEND_RUN) pytest tests/ -v --tb=short

.PHONY: test-backend-cov
test-backend-cov: ## Run backend tests with coverage report
	$(BACKEND_RUN) pytest tests/ -v --tb=short --cov=app --cov-report=term-missing

.PHONY: test-frontend
test-frontend: ## Run TypeScript type-check (requires local Node.js)
	cd $(FRONTEND_DIR) && npx tsc --noEmit

# ── Linting & Formatting ──────────────────────────────────────────────────────

.PHONY: lint
lint: lint-backend lint-frontend ## Run all linters: ruff + mypy + ESLint

.PHONY: lint-backend
lint-backend: ## Run ruff (style) and mypy (types) on the backend inside Docker
	$(BACKEND_RUN) ruff check app/ tests/
	$(BACKEND_RUN) mypy app/

.PHONY: lint-frontend
lint-frontend: ## Run ESLint on the frontend (requires local Node.js)
	cd $(FRONTEND_DIR) && npm run lint

.PHONY: fmt
fmt: ## Auto-format backend code: black (style) + ruff (auto-fix)
	$(BACKEND_RUN) black app/ tests/
	$(BACKEND_RUN) ruff check --fix app/ tests/

.PHONY: fmt-check
fmt-check: ## Check formatting without modifying files (CI-safe)
	$(BACKEND_RUN) black --check app/ tests/
	$(BACKEND_RUN) ruff check app/ tests/

# ── Backup ────────────────────────────────────────────────────────────────────
# Requires the stack to be running (make dev-d).
# Output: backups/backup_YYYYMMDD_HHMMSS.tar.gz

.PHONY: backup
backup: ## Export database + uploads volume to a timestamped tarball → backups/
	@bash scripts/backup.sh

# ── OpenAPI schema ────────────────────────────────────────────────────────────

.PHONY: openapi
openapi: ## Regenerate docs/openapi.json from the running backend
	$(COMPOSE) exec backend python generate_openapi.py

# ── Smoke test ────────────────────────────────────────────────────────────────

.PHONY: smoke-test
smoke-test: ## Start the stack, run e2e smoke tests, tear it down
	@bash scripts/smoke-test.sh

.PHONY: smoke-test-keep
smoke-test-keep: ## Same as smoke-test but leave the stack running after
	@bash scripts/smoke-test.sh --keep

# ── Pre-commit hooks ──────────────────────────────────────────────────────────

.PHONY: hooks
hooks: ## Install pre-commit hooks into .git/hooks (run once after cloning)
	pip install pre-commit
	pre-commit install
	@echo "✓ Pre-commit hooks installed. They run automatically on every git commit."

.PHONY: hooks-run
hooks-run: ## Run all pre-commit hooks against every file in the repo
	pre-commit run --all-files

.PHONY: hooks-update
hooks-update: ## Update all hook revisions to the latest upstream tags
	pre-commit autoupdate

# ── Utilities ─────────────────────────────────────────────────────────────────

.PHONY: shell-backend
shell-backend: ## Open an interactive shell in the backend container
	$(COMPOSE) exec backend /bin/bash

.PHONY: shell-db
shell-db: ## Open a psql prompt in the database container
	$(COMPOSE) exec db psql -U $${POSTGRES_USER:-postgres} $${POSTGRES_DB:-test_manager}

.PHONY: clean
clean: ## Remove Python cache files and build artifacts (local, not Docker)
	find backend -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find backend -name "*.pyc" -delete 2>/dev/null || true
	find backend -name ".mypy_cache" -exec rm -rf {} + 2>/dev/null || true
	find backend -name ".ruff_cache" -exec rm -rf {} + 2>/dev/null || true
