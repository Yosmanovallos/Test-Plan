# TestHub — AI-Powered Test Management System

[![CI](https://github.com/your-org/testhub/actions/workflows/ci.yml/badge.svg)](https://github.com/your-org/testhub/actions/workflows/ci.yml)
[![Python 3.11](https://img.shields.io/badge/python-3.11-blue.svg)](https://www.python.org/downloads/release/python-3110/)
[![Next.js 14](https://img.shields.io/badge/Next.js-14-black.svg)](https://nextjs.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> A personal Test Management System inspired by UiPath Test Manager — with AI-assisted test plan generation, test case enrichment, and requirement extraction from screenshots.

---

## Screenshots

| Dashboard | AI Generation | Test Execution |
|---|---|---|
| ![Dashboard](docs/screenshots/dashboard.png) | ![AI Generate](docs/screenshots/ai-generate.png) | ![Execution](docs/screenshots/execution.png) |

> **Note:** Run `make setup` once, then replace the images above with screenshots from `http://localhost:3000`.

---

## Tech Stack

**Backend** — FastAPI · SQLAlchemy 2 · PostgreSQL 16 + pgvector · Alembic · LiteLLM · Structlog · Pydantic v2

**Frontend** — Next.js 14 (App Router) · TypeScript · TailwindCSS · shadcn/ui · Zustand · TanStack Query

**AI Providers** — OpenAI · Anthropic · Google Gemini · Groq · Ollama (local)

**Infrastructure** — Docker · Docker Compose · GitHub Actions

---

## Quickstart

> **Requirements:** [Docker Desktop](https://www.docker.com/products/docker-desktop/) and `make`.
> On Windows use Git Bash, WSL, or any POSIX-compatible shell.

```bash
# 1. Clone the repo
git clone https://github.com/your-org/testhub.git
cd testhub

# 2. Create your .env and fill in at least one AI provider key
cp .env.example .env
#    → edit .env and set OPENAI_API_KEY (or any other provider key)

# 3. Build images, start services, run migrations, seed demo data
make setup
```

The stack is ready when you see:
```
✓ Stack is up. Frontend → http://localhost:3000  Backend → http://localhost:8000
```

**Demo credentials** (created by `make seed`):
```
Email:    demo@example.com
Password: demo123
```

### Useful commands after first setup

```bash
make dev          # start the stack (foreground, shows logs)
make dev-d        # start the stack (background)
make down         # stop the stack
make logs         # follow all logs
make test         # run all tests
make lint         # run all linters
make fmt          # auto-format backend code
```

See all available commands:
```bash
make help
```

### With local AI (Ollama)

```bash
docker compose --profile local-ai up --build
```

Then pull a model from inside the Ollama container:
```bash
docker compose exec ollama ollama pull llama3.2
```

---

## Environment Variables

Copy `.env.example` to `.env` and fill in the values you need.

| Variable | Required | Default | Description |
|---|---|---|---|
| `SECRET_KEY` | **Yes** | — | JWT signing secret. Generate with `openssl rand -hex 32`. |
| `POSTGRES_USER` | No | `postgres` | PostgreSQL username |
| `POSTGRES_PASSWORD` | No | `postgres` | PostgreSQL password |
| `POSTGRES_DB` | No | `test_manager` | PostgreSQL database name |
| `POSTGRES_SERVER` | No | `db` | PostgreSQL host (Docker service name) |
| `POSTGRES_PORT` | No | `5432` | PostgreSQL port |
| `STORAGE_LOCAL_DIR` | No | `./uploads` | Directory for uploaded files |
| `OPENAI_API_KEY` | No | — | OpenAI API key |
| `ANTHROPIC_API_KEY` | No | — | Anthropic API key |
| `GEMINI_API_KEY` | No | — | Google Gemini API key |
| `GROQ_API_KEY` | No | — | Groq API key |
| `OLLAMA_API_BASE` | No | `http://localhost:11434` | Ollama endpoint (change to `http://ollama:11434` in Docker) |
| `NEXT_PUBLIC_API_URL` | No | `http://localhost:8000/api/v1` | Backend URL visible to the browser |
| `BACKEND_PORT` | No | `8000` | Host port for the backend container |
| `FRONTEND_PORT` | No | `3000` | Host port for the frontend container |

> At least one of `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `GEMINI_API_KEY`, or `GROQ_API_KEY` must be set to use AI features.

---

## How to Add a New AI Provider

All AI calls are routed through a single LiteLLM gateway. Adding a new provider is a four-file change.

### 1. Register the models — `backend/app/ai/providers.py`

```python
PROVIDERS: Dict[str, Dict[str, Any]] = {
    # ... existing providers ...

    # New provider: Mistral
    "mistral/mistral-large-latest": {
        "tier": "paid",
        "supports_vision": False,
        "display_name": "Mistral Large",
        "description": "Strong reasoning with a large context window.",
    },
}
```

LiteLLM's model ID format is `provider/model-name`. Check the
[LiteLLM provider list](https://docs.litellm.ai/docs/providers) for the exact string.

### 2. Add the API key setting — `backend/app/core/config.py`

```python
class Settings(BaseSettings):
    # ... existing fields ...
    MISTRAL_API_KEY: Optional[str] = None
```

### 3. Document the variable — `.env.example`

```dotenv
MISTRAL_API_KEY=""
```

### 4. Test it

The `AIClient._execute_completion` method in `backend/app/ai/client.py` already reads
the key dynamically via:

```python
kwargs["api_key"] = getattr(settings, f"{model.split('/')[0].upper()}_API_KEY", None)
```

So `mistral/mistral-large-latest` will automatically pick up `MISTRAL_API_KEY`.
No further code changes needed. The new model appears in the UI's model picker
after restarting the backend.

---

## How to Add a New Entity

Follow the clean architecture layers in order. The example below adds a **Label** entity
(a tag that can be attached to test cases).

### 1. SQLAlchemy model — `backend/app/models/label.py`

```python
from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.base import Base
import uuid

class Label(Base):
    __tablename__ = "labels"

    name:       Mapped[str]       = mapped_column(String(64), nullable=False)
    color:      Mapped[str]       = mapped_column(String(7), default="#6366f1")
    project_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("projects.id"), nullable=False)
```

Export it from `backend/app/models/__init__.py` so Alembic detects it.

### 2. Pydantic schemas — `backend/app/schemas/label.py`

```python
from pydantic import BaseModel
from uuid import UUID

class LabelBase(BaseModel):
    name:  str
    color: str = "#6366f1"

class LabelCreate(LabelBase):
    project_id: UUID

class LabelUpdate(LabelBase):
    pass

class LabelRead(LabelBase):
    id:         UUID
    project_id: UUID

    model_config = {"from_attributes": True}
```

### 3. Repository — `backend/app/repositories/__init__.py`

The `BaseRepository` handles all CRUD. Just instantiate it:

```python
from app.models.label import Label
from app.schemas.label import LabelCreate, LabelUpdate
from app.repositories.base import BaseRepository

label_repo = BaseRepository[Label, LabelCreate, LabelUpdate](Label)
```

### 4. Service — `backend/app/services/label.py`

Add business logic here. Simple pass-through if no logic is needed:

```python
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories import label_repo
from app.schemas.label import LabelCreate, LabelUpdate

async def list_labels(db: AsyncSession, project_id: UUID):
    return await label_repo.get_multi(db)

async def create_label(db: AsyncSession, data: LabelCreate):
    return await label_repo.create(db, obj_in=data)
```

### 5. Router — `backend/app/api/v1/labels.py`

```python
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.api.deps import get_current_user, get_db
from app.schemas.label import LabelCreate, LabelRead
from app.services import label as label_service

router = APIRouter()

@router.get("/", response_model=list[LabelRead])
async def list_labels(db: AsyncSession = Depends(get_db), _=Depends(get_current_user)):
    return await label_service.list_labels(db)

@router.post("/", response_model=LabelRead, status_code=201)
async def create_label(data: LabelCreate, db: AsyncSession = Depends(get_db), _=Depends(get_current_user)):
    return await label_service.create_label(db, data)
```

### 6. Register the router — `backend/app/main.py`

```python
from app.api.v1 import labels   # add import

app.include_router(labels.router, prefix="/api/v1/labels", tags=["Labels"])
```

### 7. Generate and apply the migration

```bash
make migrate-new MSG="add labels table"
make migrate
```

### 8. Frontend — add types and API client

In `frontend/src/lib/types.ts`:

```typescript
export interface Label {
  id: string;
  name: string;
  color: string;
  project_id: string;
}
```

In `frontend/src/lib/api-client.ts`, add a `labels` namespace following the pattern
used by `projects`, `testPlans`, etc.

### 9. Add a page

Create `frontend/src/app/dashboard/labels/page.tsx` and add a link to it in
`frontend/src/components/layout/sidebar.tsx`.

---

## Project Structure

```
.
├── backend/                 # FastAPI application
│   ├── app/
│   │   ├── ai/              # LiteLLM gateway, agents, prompts, skills
│   │   ├── api/v1/          # HTTP routers (one file per resource)
│   │   ├── core/            # Config, DB, security, logging, exceptions
│   │   ├── models/          # SQLAlchemy ORM models
│   │   ├── repositories/    # Data-access layer (BaseRepository + instances)
│   │   ├── schemas/         # Pydantic request/response schemas
│   │   ├── services/        # Business logic
│   │   └── storage/         # File storage abstraction
│   ├── alembic/             # Database migrations
│   └── tests/               # pytest suite (SQLite in-memory)
├── frontend/                # Next.js 14 application
│   └── src/
│       ├── app/             # App Router pages
│       ├── components/      # React components (ui/, layout/, feature/)
│       ├── lib/             # API client, types, utilities
│       └── stores/          # Zustand global state
├── docs/                    # Architecture, data model, API contract
├── .github/workflows/       # GitHub Actions CI
├── docker-compose.yml       # Full stack orchestration
├── Makefile                 # Developer convenience targets
└── .env.example             # Environment variable template
```

See [`docs/architecture.md`](docs/architecture.md) for C4 diagrams and
[`docs/data-model.md`](docs/data-model.md) for the full entity-relationship diagram.

---

## Development Workflow

```bash
# Run tests
make test               # all (backend pytest + frontend tsc)
make test-backend       # backend only
make test-frontend      # frontend type-check only

# Lint & format
make lint               # ruff + mypy + eslint (read-only)
make fmt                # black + ruff --fix (modifies files)
make fmt-check          # same as lint but exits non-zero on any issue (used in CI)

# Database
make migrate            # apply pending migrations
make migrate-new MSG="add foo table"   # generate a new migration
make seed               # load demo data

# Backup
make backup             # exports DB + uploads → backups/backup_YYYYMMDD_HHMMSS.tar.gz
```

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for branch conventions, commit format, and
the pull request checklist.

---

## Changelog

See [CHANGELOG.md](CHANGELOG.md) for a version history.
