from typing import Optional
from datetime import datetime
from app.schemas.base import BaseSchema, UUIDSchema, TimestampSchema
from app.models.enums import TestStatus
import uuid

class ExecutionStepBase(BaseSchema):
    status: TestStatus = TestStatus.EXECUTING
    actual_result: Optional[str] = None

class ExecutionStepCreate(ExecutionStepBase):
    execution_id: uuid.UUID
    test_step_id: uuid.UUID
    evidence_document_id: Optional[uuid.UUID] = None

class ExecutionStepUpdate(BaseSchema):
    status: Optional[TestStatus] = None
    actual_result: Optional[str] = None
    evidence_document_id: Optional[uuid.UUID] = None

class ExecutionStepRead(ExecutionStepBase, UUIDSchema):
    execution_id: uuid.UUID
    test_step_id: uuid.UUID
    evidence_document_id: Optional[uuid.UUID] = None

class TestExecutionBase(BaseSchema):
    status: TestStatus = TestStatus.EXECUTING
    started_at: Optional[datetime] = None
    finished_at: Optional[datetime] = None
    environment: Optional[str] = None
    notes: Optional[str] = None

class TestExecutionCreate(TestExecutionBase):
    test_case_id: uuid.UUID
    test_set_id: Optional[uuid.UUID] = None
    executed_by: Optional[uuid.UUID] = None

class TestExecutionUpdate(BaseSchema):
    status: Optional[TestStatus] = None
    started_at: Optional[datetime] = None
    finished_at: Optional[datetime] = None
    environment: Optional[str] = None
    notes: Optional[str] = None

class TestExecutionRead(TestExecutionBase, UUIDSchema, TimestampSchema):
    test_case_id: uuid.UUID
    test_set_id: Optional[uuid.UUID] = None
    executed_by: Optional[uuid.UUID] = None
