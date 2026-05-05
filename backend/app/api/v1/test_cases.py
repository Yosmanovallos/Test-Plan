from typing import List
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import APIRouter, Depends
from app.core.database import get_db_session
from app.schemas.test_case import TestCaseCreate, TestCaseUpdate, TestCaseRead
from app.services.test_case import TestCaseService
from app.api.deps import get_current_user

router = APIRouter()

@router.get("/", response_model=List[TestCaseRead])
async def list_test_cases(
    test_plan_id: UUID,
    skip: int = 0, 
    limit: int = 100, 
    db: AsyncSession = Depends(get_db_session),
    current_user = Depends(get_current_user)
):
    return await TestCaseService.get_test_cases(db, test_plan_id=test_plan_id, skip=skip, limit=limit)

@router.post("/", response_model=TestCaseRead, status_code=201)
async def create_test_case(
    case_in: TestCaseCreate, 
    db: AsyncSession = Depends(get_db_session),
    current_user = Depends(get_current_user)
):
    return await TestCaseService.create_test_case(db, case_in=case_in)

@router.get("/{case_id}", response_model=TestCaseRead)
async def get_test_case(
    case_id: UUID, 
    db: AsyncSession = Depends(get_db_session),
    current_user = Depends(get_current_user)
):
    return await TestCaseService.get_test_case(db, case_id=case_id)

@router.put("/{case_id}", response_model=TestCaseRead)
async def update_test_case(
    case_id: UUID, 
    case_in: TestCaseUpdate, 
    db: AsyncSession = Depends(get_db_session),
    current_user = Depends(get_current_user)
):
    return await TestCaseService.update_test_case(db, case_id=case_id, case_in=case_in)

@router.delete("/{case_id}", response_model=TestCaseRead)
async def delete_test_case(
    case_id: UUID, 
    db: AsyncSession = Depends(get_db_session),
    current_user = Depends(get_current_user)
):
    return await TestCaseService.delete_test_case(db, case_id=case_id)
