from fastapi import FastAPI, Depends, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.config import settings
from app.core.database import get_db_session
from app.core.exceptions import AppException
from app.api.v1 import (
    ai_generation,
    models_catalog,
    auth,
    projects,
    test_plans,
    test_cases,
    executions,
    documents,
    defects,
)

app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, restrict this
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.exception_handler(AppException)
async def app_exception_handler(request: Request, exc: AppException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"message": exc.message, "detail": exc.detail},
    )

@app.get("/health")
async def health_check():
    return {"status": "ok"}

@app.get("/health/db")
async def db_health_check(db: AsyncSession = Depends(get_db_session)):
    try:
        await db.execute(text("SELECT 1"))
        return {"status": "ok", "database": "connected"}
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"status": "error", "database": "disconnected", "detail": str(e)}
        )

# Include API Routers
app.include_router(auth.router, prefix="/api/v1/auth", tags=["Auth"])
app.include_router(projects.router, prefix="/api/v1/projects", tags=["Projects"])
app.include_router(test_plans.router, prefix="/api/v1/test-plans", tags=["Test Plans"])
app.include_router(test_cases.router, prefix="/api/v1/test-cases", tags=["Test Cases"])
app.include_router(executions.router, prefix="/api/v1/executions", tags=["Executions"])
app.include_router(documents.router, prefix="/api/v1/documents", tags=["Documents"])
app.include_router(defects.router, prefix="/api/v1/defects", tags=["Defects"])
app.include_router(ai_generation.router, prefix="/api/v1/ai", tags=["AI Generation"])
app.include_router(models_catalog.router, prefix="/api/v1/models", tags=["Models Catalog"])
