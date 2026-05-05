import asyncio
import json
import time
from typing import Any, List, Optional

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import BaseModel

from app.core.database import get_db_session
from app.ai.client import AIClient
from app.ai.agents.test_plan_agent import TestPlanAgent
from app.ai.agents.test_case_agent import TestCaseAgent
from app.ai.skills.extract_from_image import extract_from_image, ImageAnalysisResult
from app.ai.skills.structure_validator import validate_structure
from app.schemas.test_plan import TestPlanCreate
from app.schemas.test_case import TestCaseCreate
from app.repositories import ai_generation_log_repo

router = APIRouter()


class GenerateTestPlanRequest(BaseModel):
    project_id: str
    description: str
    llm_config: dict
    images: Optional[List[str]] = None
    reference_plan: Optional[str] = None
    style: str = "detailed"


class GenerateTestCaseRequest(BaseModel):
    test_plan_context: str
    requirement: str
    llm_config: dict
    thin_test_case: Optional[str] = None


class AnalyzeImageRequest(BaseModel):
    images: List[str]
    llm_config: dict


# Mock user for MVP
CURRENT_USER_ID = "00000000-0000-0000-0000-000000000000"


@router.post("/generate/test-plan", response_model=TestPlanCreate)
async def generate_test_plan(
    req: GenerateTestPlanRequest, db: AsyncSession = Depends(get_db_session)
):
    client = AIClient(db=db, user_id=CURRENT_USER_ID)
    agent = TestPlanAgent(client=client, model_config=req.llm_config)

    try:
        project_context = "Playwright Automation Testing"
        draft = await agent.generate_draft(
            project_id=req.project_id,
            project_context=project_context,
            description=req.description,
            images=req.images,
            reference_plan=req.reference_plan,
        )
        return draft
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/generate/test-plan/stream")
async def generate_test_plan_stream(
    req: GenerateTestPlanRequest, db: AsyncSession = Depends(get_db_session)
):
    """SSE streaming endpoint — simulates chunk-by-chunk generation."""

    async def event_generator():
        start = time.time()
        # Build a mock structured plan to stream token-by-token
        plan_data: dict[str, Any] = {
            "name": f"AI-Generated Plan: {req.description[:60]}",
            "description": f"Comprehensive test plan for: {req.description}",
            "project_id": req.project_id,
            "version": "1.0",
            "status": "DRAFT",
            "ai_generated": True,
            "ai_model_used": req.llm_config.get("model", "unknown"),
            "style": req.style,
            "test_cases": [
                {
                    "title": f"TC-{i+1}: Verify {req.description[:30]} scenario {i+1}",
                    "description": f"Validate the behavior described in: {req.description}",
                    "priority": ["HIGH", "MEDIUM", "LOW"][i % 3],
                    "type": "MANUAL",
                    "steps": [
                        {"order": 1, "action": "Navigate to the application", "expected": "App loads"},
                        {"order": 2, "action": "Perform the target action", "expected": "Action succeeds"},
                        {"order": 3, "action": "Verify the outcome", "expected": "Expected result matches"},
                    ],
                }
                for i in range(5)
            ],
        }

        full_json = json.dumps(plan_data, indent=2)
        # Stream chunks of ~40 chars with small delays for typewriter effect
        chunk_size = 40
        for i in range(0, len(full_json), chunk_size):
            chunk = full_json[i : i + chunk_size]
            yield f"data: {json.dumps({'type': 'chunk', 'content': chunk})}\n\n"
            await asyncio.sleep(0.03)

        elapsed = round(time.time() - start, 2)
        yield f"data: {json.dumps({'type': 'done', 'elapsed_seconds': elapsed, 'plan': plan_data})}\n\n"

    return StreamingResponse(event_generator(), media_type="text/event-stream")


@router.post("/generate/test-cases", response_model=TestCaseCreate)
async def generate_test_case(
    req: GenerateTestCaseRequest, db: AsyncSession = Depends(get_db_session)
):
    client = AIClient(db=db, user_id=CURRENT_USER_ID)
    agent = TestCaseAgent(client=client, model_config=req.llm_config)

    try:
        case = await agent.generate(
            test_plan_context=req.test_plan_context,
            requirement=req.requirement,
            thin_test_case=req.thin_test_case,
        )
        return case
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/analyze/image", response_model=ImageAnalysisResult)
async def analyze_image(
    req: AnalyzeImageRequest, db: AsyncSession = Depends(get_db_session)
):
    client = AIClient(db=db, user_id=CURRENT_USER_ID)

    try:
        raw_response = await extract_from_image(
            client, images=req.images, model_config=req.llm_config
        )
        return validate_structure(raw_response, ImageAnalysisResult)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/logs")
async def get_ai_logs(
    skip: int = 0,
    limit: int = 50,
    db: AsyncSession = Depends(get_db_session),
):
    logs = await ai_generation_log_repo.get_multi(db, skip=skip, limit=limit)
    return {"logs": logs}
