from typing import List, Any
from uuid import UUID
from datetime import datetime, timezone
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException
from app.repositories import test_execution_repo, execution_step_repo
from app.schemas.execution import (
    TestExecutionCreate, TestExecutionUpdate, TestExecutionRead,
    ExecutionStepCreate, ExecutionStepUpdate, ExecutionStepRead,
)
from app.models.enums import TestStatus


class TestExecutionService:
    @staticmethod
    async def get_executions(
        db: AsyncSession, test_case_id: UUID, skip: int = 0, limit: int = 100
    ) -> List[Any]:
        executions = await test_execution_repo.get_multi(db, skip=skip, limit=limit)
        return [e for e in executions if e.test_case_id == test_case_id]

    @staticmethod
    async def start_execution(db: AsyncSession, execution_in: TestExecutionCreate) -> Any:
        execution_in.started_at = datetime.now(timezone.utc)
        execution_in.status = TestStatus.EXECUTING
        return await test_execution_repo.create(db, obj_in=execution_in)

    @staticmethod
    async def update_execution(
        db: AsyncSession, execution_id: UUID, execution_in: TestExecutionUpdate
    ) -> Any:
        execution = await test_execution_repo.get(db, id=execution_id)
        if not execution:
            raise HTTPException(status_code=404, detail="Execution not found")

        if execution_in.status in [
            TestStatus.PASSED, TestStatus.FAILED, TestStatus.BLOCKED, TestStatus.SKIPPED
        ]:
            execution_in.finished_at = datetime.now(timezone.utc)

        return await test_execution_repo.update(db, db_obj=execution, obj_in=execution_in)

    @staticmethod
    async def add_step_result(db: AsyncSession, step_in: ExecutionStepCreate) -> Any:
        execution = await test_execution_repo.get(db, id=step_in.execution_id)
        if not execution:
            raise HTTPException(status_code=404, detail="Execution not found")
        return await execution_step_repo.create(db, obj_in=step_in)

    @staticmethod
    async def update_step_result(
        db: AsyncSession, step_id: UUID, step_in: ExecutionStepUpdate
    ) -> Any:
        step = await execution_step_repo.get(db, id=step_id)
        if not step:
            raise HTTPException(status_code=404, detail="Execution Step not found")
        return await execution_step_repo.update(db, db_obj=step, obj_in=step_in)
