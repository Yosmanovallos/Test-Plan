from typing import List
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import APIRouter, Depends
from app.core.database import get_db_session
from app.schemas.execution import TestExecutionCreate, TestExecutionUpdate, TestExecutionRead, ExecutionStepCreate, ExecutionStepUpdate, ExecutionStepRead
from app.services.execution import TestExecutionService
from app.api.deps import get_current_user

router = APIRouter()

@router.get("/", response_model=List[TestExecutionRead])
async def list_executions(
    test_case_id: UUID,
    skip: int = 0, 
    limit: int = 100, 
    db: AsyncSession = Depends(get_db_session),
    current_user = Depends(get_current_user)
):
    return await TestExecutionService.get_executions(db, test_case_id=test_case_id, skip=skip, limit=limit)

@router.post("/", response_model=TestExecutionRead, status_code=201)
async def start_execution(
    execution_in: TestExecutionCreate, 
    db: AsyncSession = Depends(get_db_session),
    current_user = Depends(get_current_user)
):
    execution_in.executed_by = current_user.id
    return await TestExecutionService.start_execution(db, execution_in=execution_in)

@router.put("/{execution_id}", response_model=TestExecutionRead)
async def update_execution(
    execution_id: UUID, 
    execution_in: TestExecutionUpdate, 
    db: AsyncSession = Depends(get_db_session),
    current_user = Depends(get_current_user)
):
    return await TestExecutionService.update_execution(db, execution_id=execution_id, execution_in=execution_in)

@router.post("/steps", response_model=ExecutionStepRead, status_code=201)
async def add_step_result(
    step_in: ExecutionStepCreate, 
    db: AsyncSession = Depends(get_db_session),
    current_user = Depends(get_current_user)
):
    return await TestExecutionService.add_step_result(db, step_in=step_in)

@router.put("/steps/{step_id}", response_model=ExecutionStepRead)
async def update_step_result(
    step_id: UUID, 
    step_in: ExecutionStepUpdate, 
    db: AsyncSession = Depends(get_db_session),
    current_user = Depends(get_current_user)
):
    return await TestExecutionService.update_step_result(db, step_id=step_id, step_in=step_in)
