from typing import List
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import APIRouter, Depends
from app.core.database import get_db_session
from app.schemas.project import ProjectCreate, ProjectUpdate, ProjectRead
from app.services.project import ProjectService
from app.api.deps import get_current_user

router = APIRouter()

@router.get("/", response_model=List[ProjectRead])
async def list_projects(
    skip: int = 0, 
    limit: int = 100, 
    db: AsyncSession = Depends(get_db_session),
    current_user = Depends(get_current_user)
):
    return await ProjectService.get_projects(db, skip=skip, limit=limit)

@router.post("/", response_model=ProjectRead, status_code=201)
async def create_project(
    project_in: ProjectCreate, 
    db: AsyncSession = Depends(get_db_session),
    current_user = Depends(get_current_user)
):
    # Ensure owner_id matches current user or allow admin to set it
    project_in.owner_id = current_user.id
    return await ProjectService.create_project(db, project_in=project_in)

@router.get("/{project_id}", response_model=ProjectRead)
async def get_project(
    project_id: UUID, 
    db: AsyncSession = Depends(get_db_session),
    current_user = Depends(get_current_user)
):
    return await ProjectService.get_project(db, project_id=project_id)

@router.put("/{project_id}", response_model=ProjectRead)
async def update_project(
    project_id: UUID, 
    project_in: ProjectUpdate, 
    db: AsyncSession = Depends(get_db_session),
    current_user = Depends(get_current_user)
):
    return await ProjectService.update_project(db, project_id=project_id, project_in=project_in)

@router.delete("/{project_id}", response_model=ProjectRead)
async def delete_project(
    project_id: UUID, 
    db: AsyncSession = Depends(get_db_session),
    current_user = Depends(get_current_user)
):
    return await ProjectService.delete_project(db, project_id=project_id)
