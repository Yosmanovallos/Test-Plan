# Contributing to TestHub

Thank you for taking the time to contribute. This document covers everything you need
to go from a fresh clone to an approved pull request.

---

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [Local Setup](#local-setup)
3. [Branch Naming](#branch-naming)
4. [Commit Messages](#commit-messages)
5. [Development Workflow](#development-workflow)
6. [Code Standards](#code-standards)
7. [Testing](#testing)
8. [Pull Request Checklist](#pull-request-checklist)
9. [Reporting Bugs](#reporting-bugs)

---

## Prerequisites

| Tool | Minimum version | Purpose |
|---|---|---|
| Docker Desktop | 24.x | Run the full stack |
| Docker Compose | v2 (bundled with Docker Desktop) | Orchestrate services |
| make | any | Run dev commands |
| Node.js | 20 LTS | Frontend lint and type-check (`make lint-frontend`, `make test-frontend`) |
| Git | 2.x | Version control |

> Python does **not** need to be installed locally — all backend operations run inside
> Docker via `make` targets.

---

## Local Setup

```bash
# 1. Fork and clone
git clone https://github.com/your-org/testhub.git
cd testhub

# 2. Create your .env (you only need one AI provider key to work locally)
cp .env.example .env
# Edit .env: set SECRET_KEY and at least one AI key

# 3. Build images, start services, run migrations, seed demo data
make setup

# 4. Install frontend Node dependencies for local linting and type-checking
cd frontend && npm ci && cd ..
```

The app is ready at `http://localhost:3000`.

---

## Branch Naming

```
<type>/<short-description>
```

| Type | When to use |
|---|---|
| `feat/` | New feature or behaviour |
| `fix/` | Bug fix |
| `refactor/` | Code change that neither fixes a bug nor adds a feature |
| `test/` | Adding or improving tests |
| `docs/` | Documentation only |
| `chore/` | Tooling, CI, dependencies, config |

**Examples:**

```
feat/add-label-entity
fix/execution-status-not-persisted
docs/update-ai-provider-guide
chore/upgrade-litellm-2.x
```

Branches must be cut from `main` and merged back into `main` via pull request.

---

## Commit Messages

This project follows [Conventional Commits](https://www.conventionalcommits.org/).

```
<type>(<scope>): <short summary in imperative mood>

[optional body — explain WHY, not WHAT]

[optional footer — breaking changes, issue refs]
```

**Types:** `feat` · `fix` · `docs` · `refactor` · `test` · `chore` · `perf`

**Scope** (optional): the layer or module changed — e.g. `api`, `ai`, `frontend`,
`migrations`, `ci`.

**Examples:**

```
feat(api): add label entity with CRUD endpoints
fix(ai): handle missing API key without 500 error
refactor(repo): extract soft-delete logic into BaseRepository
test(api): add coverage for execution step update endpoint
chore(ci): cache Poetry venv across jobs
docs: add How to Add a New Entity guide to README
```

Rules:
- Summary is lowercase, imperative mood ("add" not "adds" / "added"), no trailing period.
- Body explains *why* the change was made, not *what* changed (the diff shows that).
- Mark breaking changes with `BREAKING CHANGE:` in the footer.

---

## Development Workflow

```bash
# Start the stack (background)
make dev-d

# Make your changes, then...

# Format backend code
make fmt

# Check for lint/type errors
make lint

# Run all tests
make test

# When you're done for the day
make down
```

### Generating a database migration

Any time you add or modify a SQLAlchemy model, generate a migration:

```bash
make migrate-new MSG="add labels table"
make migrate
```

Always review the generated file in `backend/alembic/versions/` before committing —
Alembic's autogenerate is not 100% accurate for complex changes.

### Regenerating the OpenAPI schema

After adding or changing endpoints:

```bash
make openapi
```

This updates `docs/openapi.json` and `docs/api-contract.md`.

---

## Code Standards

### Backend (Python)

| Tool | What it checks | Run with |
|---|---|---|
| `black` | Formatting | `make fmt` |
| `ruff` | Style, imports, common bugs | `make lint-backend` |
| `mypy` | Static types | `make lint-backend` |

Key rules (enforced by CI):

- Type hints are required on all function signatures.
- Never call AI providers directly — always go through `app/ai/client.py`.
- Never put business logic in API routers — delegate to the service layer.
- Use custom exception classes from `app/core/exceptions.py`; never bare `except:`.
- Use `structlog` for logging; never `print()` in production code.
- Follow the layer order: `router → service → repository → model`.

### Frontend (TypeScript)

| Tool | What it checks | Run with |
|---|---|---|
| `eslint` | Style and common React issues | `make lint-frontend` |
| `tsc --noEmit` | TypeScript types | `make test-frontend` |

Key rules:

- Strict TypeScript mode is enabled — no `any` without a comment explaining why.
- Server state via TanStack Query; global UI state via Zustand.
- All API calls go through `src/lib/api-client.ts`; never `fetch` or `axios` directly in components.

---

## Testing

### Backend

Tests live in `backend/tests/` and use `pytest` with `asyncio` mode.
The test database is SQLite in-memory — no external services are needed.

```bash
make test-backend          # run all tests
make test-backend-cov      # run with coverage report
```

**Every new feature must include tests.** For a new entity, add at minimum:
- A happy-path CRUD test in `tests/test_api_v1.py`
- A repository test in `tests/test_repositories.py` if the repository has custom query logic

### Frontend

```bash
make test-frontend         # TypeScript type-check (tsc --noEmit)
make lint-frontend         # ESLint
```

---

## Pull Request Checklist

Before opening a PR, verify each item:

- [ ] Branch is cut from an up-to-date `main`
- [ ] `make fmt-check` passes (no formatting issues)
- [ ] `make lint` passes (no ruff, mypy, or eslint errors)
- [ ] `make test` passes (all pytest and tsc checks green)
- [ ] New feature includes tests (see [Testing](#testing))
- [ ] New entity follows all 9 steps in the [README guide](README.md#how-to-add-a-new-entity)
- [ ] New AI provider follows all 4 steps in the [README guide](README.md#how-to-add-a-new-ai-provider)
- [ ] Migration generated and reviewed if models changed (`make migrate-new`)
- [ ] `CHANGELOG.md` updated under `[Unreleased]`
- [ ] PR title follows Conventional Commits format
- [ ] PR description explains *why* the change is needed

CI runs automatically on every push and PR. All three jobs
(`backend-lint`, `backend-test`, `frontend`) must be green before merging.

---

## Reporting Bugs

Open a GitHub issue with:

1. **Steps to reproduce** — exact sequence of actions
2. **Expected behavior** — what should have happened
3. **Actual behavior** — what actually happened, including error messages
4. **Environment** — OS, Docker version, which AI provider was active
5. **Logs** — output of `make logs-backend` or `make logs-frontend` at the time of the error
