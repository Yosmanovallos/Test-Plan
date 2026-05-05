from typing import List, Any
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException
from app.repositories import project_repo
from app.schemas.project import ProjectCreate, ProjectUpdate


class ProjectService:
    @staticmethod
    async def get_projects(db: AsyncSession, skip: int = 0, limit: int = 100) -> List[Any]:
        return await project_repo.get_multi(db, skip=skip, limit=limit)

    @staticmethod
    async def get_project(db: AsyncSession, project_id: UUID) -> Any:
        project = await project_repo.get(db, id=project_id)
        if not project:
            raise HTTPException(status_code=404, detail="Project not found")
        return project

    @staticmethod
    async def create_project(db: AsyncSession, project_in: ProjectCreate) -> Any:
        return await project_repo.create(db, obj_in=project_in)

    @staticmethod
    async def update_project(db: AsyncSession, project_id: UUID, project_in: ProjectUpdate) -> Any:
        project = await project_repo.get(db, id=project_id)
        if not project:
            raise HTTPException(status_code=404, detail="Project not found")
        return await project_repo.update(db, db_obj=project, obj_in=project_in)

    @staticmethod
    async def delete_project(db: AsyncSession, project_id: UUID) -> Any:
        project = await project_repo.get(db, id=project_id)
        if not project:
            raise HTTPException(status_code=404, detail="Project not found")
        return await project_repo.remove(db, id=project_id)
