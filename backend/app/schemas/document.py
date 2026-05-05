from app.schemas.base import BaseSchema, UUIDSchema, TimestampSchema
from app.models.enums import EntityType
import uuid

class DocumentBase(BaseSchema):
    related_entity_type: EntityType
    related_entity_id: uuid.UUID
    filename: str
    mime_type: str
    size: int
    storage_path: str

class DocumentCreate(DocumentBase):
    project_id: uuid.UUID
    uploaded_by: uuid.UUID

class DocumentRead(DocumentBase, UUIDSchema, TimestampSchema):
    project_id: uuid.UUID
    uploaded_by: uuid.UUID
