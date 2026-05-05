from typing import List, Any
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException
from app.repositories import test_plan_repo
from app.schemas.test_plan import TestPlanCreate, TestPlanUpdate


class TestPlanService:
    @staticmethod
    async def get_test_plans(
        db: AsyncSession, project_id: UUID, skip: int = 0, limit: int = 100
    ) -> List[Any]:
        plans = await test_plan_repo.get_multi(db, skip=skip, limit=limit)
        return [p for p in plans if p.project_id == project_id]

    @staticmethod
    async def get_test_plan(db: AsyncSession, plan_id: UUID) -> Any:
        plan = await test_plan_repo.get(db, id=plan_id)
        if not plan:
            raise HTTPException(status_code=404, detail="Test Plan not found")
        return plan

    @staticmethod
    async def create_test_plan(db: AsyncSession, plan_in: TestPlanCreate) -> Any:
        return await test_plan_repo.create(db, obj_in=plan_in)

    @staticmethod
    async def update_test_plan(db: AsyncSession, plan_id: UUID, plan_in: TestPlanUpdate) -> Any:
        plan = await test_plan_repo.get(db, id=plan_id)
        if not plan:
            raise HTTPException(status_code=404, detail="Test Plan not found")
        return await test_plan_repo.update(db, db_obj=plan, obj_in=plan_in)

    @staticmethod
    async def delete_test_plan(db: AsyncSession, plan_id: UUID) -> Any:
        plan = await test_plan_repo.get(db, id=plan_id)
        if not plan:
            raise HTTPException(status_code=404, detail="Test Plan not found")
        return await test_plan_repo.remove(db, id=plan_id)
