from typing import Optional
from app.schemas.base import BaseSchema, UUIDSchema
import uuid

class TestStepBase(BaseSchema):
    order: int
    action: str
    expected_result: Optional[str] = None
    data: Optional[str] = None

class TestStepCreate(TestStepBase):
    test_case_id: uuid.UUID

class TestStepUpdate(BaseSchema):
    order: Optional[int] = None
    action: Optional[str] = None
    expected_result: Optional[str] = None
    data: Optional[str] = None

class TestStepRead(TestStepBase, UUIDSchema):
    test_case_id: uuid.UUID
