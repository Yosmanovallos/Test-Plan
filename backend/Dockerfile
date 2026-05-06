# ──────────────────────────────────────────
# Stage 1 – builder: installs dependencies into an isolated venv
# ──────────────────────────────────────────
FROM python:3.11-slim AS builder

WORKDIR /build

ENV POETRY_NO_INTERACTION=1 \
    POETRY_VIRTUALENVS_IN_PROJECT=1 \
    POETRY_VERSION=1.7.1

RUN pip install --no-cache-dir "poetry==$POETRY_VERSION"

COPY pyproject.toml poetry.lock* ./

# Install only production deps; skip the project itself (no src install needed)
RUN poetry install --only main --no-root

# ──────────────────────────────────────────
# Stage 2 – runtime: minimal image with the app
# ──────────────────────────────────────────
FROM python:3.11-slim AS runtime

WORKDIR /app

# libpq5 is required by psycopg2-binary at runtime
RUN apt-get update \
    && apt-get install -y --no-install-recommends libpq5 \
    && rm -rf /var/lib/apt/lists/*

# Non-root user for security
RUN addgroup --system app && adduser --system --ingroup app app

# Copy the pre-built virtual environment from the builder stage
COPY --from=builder /build/.venv /app/.venv

# Copy application source
COPY --chown=app:app . .

# Pre-create uploads dir so app user can write to it
RUN mkdir -p /app/uploads && chown app:app /app/uploads

ENV PATH="/app/.venv/bin:$PATH" \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

USER app

EXPOSE 8000

# Run migrations, seed, then start the server
CMD ["/bin/sh", "-c", "python -m alembic upgrade head && python seed.py && python -m uvicorn app.main:app --host 0.0.0.0 --port 8000"]
