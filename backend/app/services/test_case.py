from typing import List, Any
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException
from app.repositories import test_case_repo, test_step_repo
from app.schemas.test_case import TestCaseCreate, TestCaseUpdate


class TestCaseService:
    @staticmethod
    async def get_test_cases(
        db: AsyncSession, test_plan_id: UUID, skip: int = 0, limit: int = 100
    ) -> List[Any]:
        cases = await test_case_repo.get_multi(db, skip=skip, limit=limit)
        return [c for c in cases if c.test_plan_id == test_plan_id]

    @staticmethod
    async def get_test_case(db: AsyncSession, case_id: UUID) -> Any:
        case = await test_case_repo.get(db, id=case_id)
        if not case:
            raise HTTPException(status_code=404, detail="Test Case not found")
        return case

    @staticmethod
    async def create_test_case(db: AsyncSession, case_in: TestCaseCreate) -> Any:
        return await test_case_repo.create(db, obj_in=case_in)

    @staticmethod
    async def update_test_case(db: AsyncSession, case_id: UUID, case_in: TestCaseUpdate) -> Any:
        case = await test_case_repo.get(db, id=case_id)
        if not case:
            raise HTTPException(status_code=404, detail="Test Case not found")
        return await test_case_repo.update(db, db_obj=case, obj_in=case_in)

    @staticmethod
    async def delete_test_case(db: AsyncSession, case_id: UUID) -> Any:
        case = await test_case_repo.get(db, id=case_id)
        if not case:
            raise HTTPException(status_code=404, detail="Test Case not found")
        return await test_case_repo.remove(db, id=case_id)
