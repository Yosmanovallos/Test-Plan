import uuid as uuid_mod
from typing import List, Any
from uuid import UUID
from fastapi import UploadFile, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.storage.base import StorageService
from app.repositories import document_repo
from app.schemas.document import DocumentCreate
from app.models.enums import EntityType


class DocumentService:
    @staticmethod
    async def upload_document(
        db: AsyncSession,
        storage: StorageService,
        file: UploadFile,
        project_id: UUID,
        entity_type: EntityType,
        entity_id: UUID,
        user_id: UUID,
    ) -> Any:

        file_uuid = str(uuid_mod.uuid4())
        filename = file.filename or "unknown"
        storage_path = f"{project_id}/{entity_type.value}/{entity_id}/{file_uuid}_{filename}"

        # Save file
        await storage.save(storage_path, file.file)

        # Determine size
        file.file.seek(0, 2)
        size = file.file.tell()
        file.file.seek(0)

        # Save to DB
        doc_in = DocumentCreate(
            project_id=project_id,
            uploaded_by=user_id,
            related_entity_type=entity_type,
            related_entity_id=entity_id,
            filename=filename,
            mime_type=file.content_type or "application/octet-stream",
            size=size,
            storage_path=storage_path,
        )

        return await document_repo.create(db, obj_in=doc_in)

    @staticmethod
    async def get_documents(db: AsyncSession, entity_type: EntityType, entity_id: UUID) -> List[Any]:
        docs = await document_repo.get_multi(db, limit=1000)
        return [d for d in docs if d.related_entity_type == entity_type and d.related_entity_id == entity_id]

    @staticmethod
    async def get_document(db: AsyncSession, doc_id: UUID) -> Any:
        doc = await document_repo.get(db, id=doc_id)
        if not doc:
            raise HTTPException(status_code=404, detail="Document not found")
        return doc

    @staticmethod
    async def delete_document(db: AsyncSession, storage: StorageService, doc_id: UUID) -> Any:
        doc = await document_repo.get(db, id=doc_id)
        if not doc:
            raise HTTPException(status_code=404, detail="Document not found")

        # Delete from storage
        await storage.delete(doc.storage_path)

        # Delete from DB
        return await document_repo.remove(db, id=doc_id)
