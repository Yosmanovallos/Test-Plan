from typing import List
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import APIRouter, Depends
from app.core.database import get_db_session
from app.schemas.defect import DefectCreate, DefectUpdate, DefectRead
from app.services.defect import DefectService
from app.api.deps import get_current_user

router = APIRouter()

@router.get("/", response_model=List[DefectRead])
async def list_defects(
    test_execution_id: UUID,
    skip: int = 0, 
    limit: int = 100, 
    db: AsyncSession = Depends(get_db_session),
    current_user = Depends(get_current_user)
):
    return await DefectService.get_defects(db, test_execution_id=test_execution_id, skip=skip, limit=limit)

@router.post("/", response_model=DefectRead, status_code=201)
async def create_defect(
    defect_in: DefectCreate, 
    db: AsyncSession = Depends(get_db_session),
    current_user = Depends(get_current_user)
):
    return await DefectService.create_defect(db, defect_in=defect_in)

@router.get("/{defect_id}", response_model=DefectRead)
async def get_defect(
    defect_id: UUID, 
    db: AsyncSession = Depends(get_db_session),
    current_user = Depends(get_current_user)
):
    return await DefectService.get_defect(db, defect_id=defect_id)

@router.put("/{defect_id}", response_model=DefectRead)
async def update_defect(
    defect_id: UUID, 
    defect_in: DefectUpdate, 
    db: AsyncSession = Depends(get_db_session),
    current_user = Depends(get_current_user)
):
    return await DefectService.update_defect(db, defect_id=defect_id, defect_in=defect_in)

@router.delete("/{defect_id}", response_model=DefectRead)
async def delete_defect(
    defect_id: UUID, 
    db: AsyncSession = Depends(get_db_session),
    current_user = Depends(get_current_user)
):
    return await DefectService.delete_defect(db, defect_id=defect_id)
