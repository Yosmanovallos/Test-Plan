from typing import Optional
from app.schemas.base import BaseSchema, UUIDSchema, TimestampSchema
from app.models.enums import Priority
import uuid

class RequirementBase(BaseSchema):
    external_id: Optional[str] = None
    title: str
    description: Optional[str] = None
    priority: Priority = Priority.MEDIUM

class RequirementCreate(RequirementBase):
    project_id: uuid.UUID

class RequirementUpdate(BaseSchema):
    external_id: Optional[str] = None
    title: Optional[str] = None
    description: Optional[str] = None
    priority: Optional[Priority] = None

class RequirementRead(RequirementBase, UUIDSchema, TimestampSchema):
    project_id: uuid.UUID
