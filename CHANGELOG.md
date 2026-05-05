# Changelog

All notable changes to TestHub are documented here.

Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Version numbers follow [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [Unreleased]

### Added
- Multi-stage Dockerfiles for backend (Poetry builder + slim runtime) and frontend (standalone Next.js)
- Production-ready `docker-compose.yml` with healthchecks, named volumes, and isolated networks
- `Makefile` with targets: `setup`, `dev`, `test`, `migrate`, `seed`, `lint`, `fmt`, `backup`, `hooks`
- GitHub Actions CI workflow: `backend-lint` (ruff + mypy), `backend-test` (pytest), `frontend` (tsc + eslint)
- `README.md` with quickstart, full env-var table, and step-by-step guides for adding AI providers and entities
- `CONTRIBUTING.md` with branch conventions, commit format, code standards, and PR checklist
- `CHANGELOG.md` (this file)
- `.pre-commit-config.yaml` with hooks for ruff, black, mypy, prettier, and eslint
- `frontend/.prettierrc` and `frontend/.prettierignore`; `prettier` added to frontend devDependencies
- `scripts/backup.sh` — exports PostgreSQL dump + uploads Docker volume to a timestamped tarball with MANIFEST
- `scripts/smoke-test.sh` — starts the stack, runs a full end-to-end API scenario, tears it down; `make smoke-test`
- Missing dev dependencies declared in `pyproject.toml`: `mypy`, `pytest-asyncio`, `httpx`, `aiosqlite`, `pre-commit`
- `.gitignore` covering Python, Node, Docker artifacts, uploads, backups, and IDE files
- `docs/screenshots/` placeholder directory

---

## [0.1.0] — 2026-05-05

Initial MVP release covering Phases 0–5.

### Added

#### Phase 0 — Foundation
- PostgreSQL 16 database with pgvector extension via Docker Compose
- Async SQLAlchemy 2 ORM with UUID primary keys and soft-delete base model
- Alembic migrations (initial schema)
- FastAPI application factory with CORS middleware and global exception handler
- JWT authentication (`python-jose` + `passlib/bcrypt`): login endpoint and `get_current_user` dependency
- Pydantic v2 settings with `.env` file support (`pydantic-settings`)
- Structured logging via `structlog`
- Custom exception hierarchy (`AppException` and subclasses)

#### Phase 1 — Data Model
- SQLAlchemy models: `User`, `Project`, `Requirement`, `TestPlan`, `TestCase`, `TestStep`, `TestSet`, `TestExecution`, `ExecutionStep`, `Document`, `Defect`, `AIGenerationLog`, `AIModelConfig`
- Pydantic schemas for all models (Create / Update / Read variants)
- `BaseRepository` generic class with `get`, `get_multi`, `create`, `update`, `remove` (soft-delete aware)
- Repository instances for all entities

#### Phase 2 — REST API
- Full CRUD endpoints for Projects, Test Plans, Test Cases, Test Steps
- Test Set management
- Test Execution lifecycle: start, update status, record step results
- Document upload and download (local file-system storage with abstraction layer)
- Defect tracking (create, update, link to execution)
- `/health` and `/health/db` endpoints

#### Phase 3 — AI Integration
- `AIClient` unified gateway using LiteLLM with automatic retry (tenacity: 3 attempts, exponential backoff)
- Supported providers: OpenAI, Anthropic, Google Gemini, Groq, Ollama (local)
- Model catalog endpoint (`GET /api/v1/models/`) with tier and vision-support metadata
- `TestPlanAgent`: generates a full test plan from a user-supplied context string
- `TestCaseAgent`: generates individual test cases and enriches existing ones
- Vision skill (`extract_from_image`): sends screenshots to vision-capable models and parses structured test case output
- Jinja2 prompt versioning (`test_plan_v1.jinja`, `test_case_v1.jinja`, `image_analysis_v1.jinja`)
- AI generation log: records model, provider, token counts, cost estimate, latency, and raw output
- REST endpoints: `POST /api/v1/ai/generate/test-plan`, `POST /api/v1/ai/generate/test-cases`, `POST /api/v1/ai/analyze/image`, `GET /api/v1/ai/logs`

#### Phase 4 — Frontend
- Next.js 14 with App Router and TypeScript strict mode
- TailwindCSS + shadcn/ui component library
- Authenticated layout with sidebar navigation
- Pages: Dashboard, Projects, Test Plans, Test Cases, Executions, Documents, Defects
- AI hub pages: Generate (test plans), From Image, Logs
- AI settings page: provider configuration and model selection
- Zustand global state store (auth, UI settings)
- TanStack Query for server state with cache invalidation
- Shared components: `StatusBadge`, `ModelPicker`, `ImageDropzone`, `StreamingOutput`, `ValidationPanel`
- Axios API client (`src/lib/api-client.ts`) with request/response interceptors

#### Phase 5 — Testing & Polish
- pytest suite with async fixtures and SQLite in-memory test database
- `tests/test_api_v1.py`: integration tests for all REST endpoints
- `tests/test_ai_layer.py`: unit tests for the AI client and agents
- `tests/test_repositories.py`: unit tests for the base repository
- `generate_openapi.py` script and generated `docs/openapi.json`
- `docs/api-contract.md` — auto-generated endpoint listing
- `docs/architecture.md` — C4 context, container, and component diagrams
- `docs/data-model.md` — entity-relationship diagram (Mermaid)
- `docs/ai-integration.md` — LiteLLM gateway and vision flow documentation
- Database seed script (`seed.py`) with demo user, project, and AI model configs

---

[Unreleased]: https://github.com/your-org/testhub/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/your-org/testhub/releases/tag/v0.1.0
