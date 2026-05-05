# AI-Powered Test Management System (MVP)

## Project Overview
This is a personal Test Management System inspired by UiPath Test Manager. It allows for the creation, management, and execution of Test Plans and Test Cases with heavy integration of AI. The AI models (OpenAI, Anthropic Claude, Google Gemini, Groq, Ollama) assist in generating test plans, enriching test cases, and extracting testing requirements from images.

## Coding Standards

### General
- **Clean Architecture**: API -> Service -> Repository -> Model. Never skip layers.
- **SOLID & DRY**: Follow SOLID principles. Keep code DRY. No business logic in API routes.
- **Testing**: **EVERY NEW FEATURE MUST INCLUDE TESTS.**

### Python (Backend)
- **Formatting & Linting**: Use `black` for formatting and `ruff` for linting.
- **Type Hints**: Type hints are strictly required everywhere.
- **Error Handling**: Use custom exception classes. Never use bare `except:` clauses.
- **Logging**: Use `structlog` for structured logging.
- **AI Integration**: All AI calls must go through ONE central client (`backend/app/ai/client.py`). Never call providers directly elsewhere.

### TypeScript / Next.js (Frontend)
- **Framework**: Next.js 14 (App Router).
- **Language**: TypeScript with Strict Mode enabled.
- **Linting**: Use ESLint.
- **Styling**: TailwindCSS and shadcn/ui.
- **State Management**: Zustand for global state, TanStack Query for server state.
- **Logging**: Unified logger on the frontend.

## Commit Conventions
Follow Conventional Commits (e.g., `feat:`, `fix:`, `docs:`, `refactor:`, `test:`, `chore:`).

## How to Run

### Local Environment
1. Ensure Docker and docker-compose are installed.
2. Copy `.env.example` to `.env` and fill in your API keys.
3. Run the complete stack:
   ```bash
   docker-compose up --build
   ```
4. To include local LLM support via Ollama, use the respective profile if configured.
