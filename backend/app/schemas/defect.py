from typing import Optional
from app.schemas.base import BaseSchema, UUIDSchema, TimestampSchema
from app.models.enums import DefectSeverity, DefectStatus
import uuid

class DefectBase(BaseSchema):
    title: str
    description: Optional[str] = None
    severity: DefectSeverity = DefectSeverity.MAJOR
    status: DefectStatus = DefectStatus.OPEN
    external_url: Optional[str] = None

class DefectCreate(DefectBase):
    test_execution_id: uuid.UUID

class DefectUpdate(BaseSchema):
    title: Optional[str] = None
    description: Optional[str] = None
    severity: Optional[DefectSeverity] = None
    status: Optional[DefectStatus] = None
    external_url: Optional[str] = None

class DefectRead(DefectBase, UUIDSchema, TimestampSchema):
    test_execution_id: uuid.UUID
