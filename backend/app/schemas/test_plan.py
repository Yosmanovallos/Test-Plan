from typing import Optional
from app.schemas.base import BaseSchema, UUIDSchema, TimestampSchema
from app.models.enums import TestStatus
import uuid

class TestPlanBase(BaseSchema):
    name: str
    description: Optional[str] = None
    version: str = "1.0"
    status: TestStatus = TestStatus.DRAFT
    ai_generated: bool = False
    ai_model_used: Optional[str] = None

class TestPlanCreate(TestPlanBase):
    project_id: uuid.UUID

class TestPlanUpdate(BaseSchema):
    name: Optional[str] = None
    description: Optional[str] = None
    version: Optional[str] = None
    status: Optional[TestStatus] = None

class TestPlanRead(TestPlanBase, UUIDSchema, TimestampSchema):
    project_id: uuid.UUID
