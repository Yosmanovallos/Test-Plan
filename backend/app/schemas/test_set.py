from typing import Optional, List
from app.schemas.base import BaseSchema, UUIDSchema, TimestampSchema
import uuid

class TestSetBase(BaseSchema):
    name: str
    description: Optional[str] = None

class TestSetCreate(TestSetBase):
    project_id: uuid.UUID
    test_case_ids: Optional[List[uuid.UUID]] = []

class TestSetUpdate(BaseSchema):
    name: Optional[str] = None
    description: Optional[str] = None
    test_case_ids: Optional[List[uuid.UUID]] = None

class TestSetRead(TestSetBase, UUIDSchema, TimestampSchema):
    project_id: uuid.UUID
