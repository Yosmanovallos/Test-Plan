from typing import List, Any
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException
from app.repositories import defect_repo
from app.schemas.defect import DefectCreate, DefectUpdate


class DefectService:
    @staticmethod
    async def get_defects(
        db: AsyncSession, test_execution_id: UUID, skip: int = 0, limit: int = 100
    ) -> List[Any]:
        defects = await defect_repo.get_multi(db, skip=skip, limit=limit)
        return [d for d in defects if d.test_execution_id == test_execution_id]

    @staticmethod
    async def get_defect(db: AsyncSession, defect_id: UUID) -> Any:
        defect = await defect_repo.get(db, id=defect_id)
        if not defect:
            raise HTTPException(status_code=404, detail="Defect not found")
        return defect

    @staticmethod
    async def create_defect(db: AsyncSession, defect_in: DefectCreate) -> Any:
        return await defect_repo.create(db, obj_in=defect_in)

    @staticmethod
    async def update_defect(db: AsyncSession, defect_id: UUID, defect_in: DefectUpdate) -> Any:
        defect = await defect_repo.get(db, id=defect_id)
        if not defect:
            raise HTTPException(status_code=404, detail="Defect not found")
        return await defect_repo.update(db, db_obj=defect, obj_in=defect_in)

    @staticmethod
    async def delete_defect(db: AsyncSession, defect_id: UUID) -> Any:
        defect = await defect_repo.get(db, id=defect_id)
        if not defect:
            raise HTTPException(status_code=404, detail="Defect not found")
        return await defect_repo.remove(db, id=defect_id)
