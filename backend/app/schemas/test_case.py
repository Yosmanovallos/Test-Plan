from typing import Optional, List
from app.schemas.base import BaseSchema, UUIDSchema, TimestampSchema
from app.models.enums import TestStatus, TestCaseType, Priority
import uuid

class TestCaseBase(BaseSchema):
    title: str
    description: Optional[str] = None
    preconditions: Optional[str] = None
    type: TestCaseType = TestCaseType.MANUAL
    priority: Priority = Priority.MEDIUM
    status: TestStatus = TestStatus.DRAFT
    ai_generated: bool = False

class TestCaseCreate(TestCaseBase):
    test_plan_id: uuid.UUID
    requirement_id: Optional[uuid.UUID] = None

class TestCaseUpdate(BaseSchema):
    title: Optional[str] = None
    description: Optional[str] = None
    preconditions: Optional[str] = None
    type: Optional[TestCaseType] = None
    priority: Optional[Priority] = None
    status: Optional[TestStatus] = None
    requirement_id: Optional[uuid.UUID] = None

class TestCaseRead(TestCaseBase, UUIDSchema, TimestampSchema):
    test_plan_id: uuid.UUID
    requirement_id: Optional[uuid.UUID] = None
