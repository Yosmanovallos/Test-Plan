from typing import List
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import APIRouter, Depends
from app.core.database import get_db_session
from app.schemas.test_plan import TestPlanCreate, TestPlanUpdate, TestPlanRead
from app.services.test_plan import TestPlanService
from app.api.deps import get_current_user

router = APIRouter()

@router.get("/", response_model=List[TestPlanRead])
async def list_test_plans(
    project_id: UUID,
    skip: int = 0, 
    limit: int = 100, 
    db: AsyncSession = Depends(get_db_session),
    current_user = Depends(get_current_user)
):
    return await TestPlanService.get_test_plans(db, project_id=project_id, skip=skip, limit=limit)

@router.post("/", response_model=TestPlanRead, status_code=201)
async def create_test_plan(
    plan_in: TestPlanCreate, 
    db: AsyncSession = Depends(get_db_session),
    current_user = Depends(get_current_user)
):
    return await TestPlanService.create_test_plan(db, plan_in=plan_in)

@router.get("/{plan_id}", response_model=TestPlanRead)
async def get_test_plan(
    plan_id: UUID, 
    db: AsyncSession = Depends(get_db_session),
    current_user = Depends(get_current_user)
):
    return await TestPlanService.get_test_plan(db, plan_id=plan_id)

@router.put("/{plan_id}", response_model=TestPlanRead)
async def update_test_plan(
    plan_id: UUID, 
    plan_in: TestPlanUpdate, 
    db: AsyncSession = Depends(get_db_session),
    current_user = Depends(get_current_user)
):
    return await TestPlanService.update_test_plan(db, plan_id=plan_id, plan_in=plan_in)

@router.delete("/{plan_id}", response_model=TestPlanRead)
async def delete_test_plan(
    plan_id: UUID, 
    db: AsyncSession = Depends(get_db_session),
    current_user = Depends(get_current_user)
):
    return await TestPlanService.delete_test_plan(db, plan_id=plan_id)
