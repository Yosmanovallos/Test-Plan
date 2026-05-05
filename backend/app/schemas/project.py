from typing import Optional
from app.schemas.base import BaseSchema, UUIDSchema, TimestampSchema
import uuid

class ProjectBase(BaseSchema):
    name: str
    description: Optional[str] = None
    key: str
    status: str = "ACTIVE"

class ProjectCreate(ProjectBase):
    owner_id: Optional[uuid.UUID] = None

class ProjectUpdate(BaseSchema):
    name: Optional[str] = None
    description: Optional[str] = None
    key: Optional[str] = None
    status: Optional[str] = None

class ProjectRead(ProjectBase, UUIDSchema, TimestampSchema):
    owner_id: uuid.UUID
