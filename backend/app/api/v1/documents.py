from typing import List
from uuid import UUID
from fastapi import APIRouter, Depends, UploadFile, File, Form, Response
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db_session
from app.schemas.document import DocumentRead
from app.services.document import DocumentService
from app.api.deps import get_current_user
from app.storage.base import StorageService
from app.storage.deps import get_storage_service
from app.models.enums import EntityType

router = APIRouter()

@router.post("/upload", response_model=DocumentRead, status_code=201)
async def upload_document(
    project_id: UUID = Form(...),
    entity_type: EntityType = Form(...),
    entity_id: UUID = Form(...),
    file: UploadFile = File(...),
    db: AsyncSession = Depends(get_db_session),
    storage: StorageService = Depends(get_storage_service),
    current_user = Depends(get_current_user)
):
    return await DocumentService.upload_document(
        db=db,
        storage=storage,
        file=file,
        project_id=project_id,
        entity_type=entity_type,
        entity_id=entity_id,
        user_id=current_user.id
    )

@router.get("/", response_model=List[DocumentRead])
async def list_documents(
    entity_type: EntityType,
    entity_id: UUID,
    db: AsyncSession = Depends(get_db_session),
    current_user = Depends(get_current_user)
):
    return await DocumentService.get_documents(db, entity_type=entity_type, entity_id=entity_id)

@router.get("/download/{file_path:path}")
async def download_document(
    file_path: str,
    storage: StorageService = Depends(get_storage_service)
):
    content = await storage.read(file_path)
    # Detect mime type from file_path in a real app
    return Response(content=content)

@router.delete("/{doc_id}", response_model=DocumentRead)
async def delete_document(
    doc_id: UUID,
    db: AsyncSession = Depends(get_db_session),
    storage: StorageService = Depends(get_storage_service),
    current_user = Depends(get_current_user)
):
    return await DocumentService.delete_document(db, storage=storage, doc_id=doc_id)
