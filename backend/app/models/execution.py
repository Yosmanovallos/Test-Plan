import uuid
from datetime import datetime
from sqlalchemy import String, Text, ForeignKey, DateTime, Enum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Uuid as UUID
from typing import List
from app.models.base import Base, UUIDMixin, TimestampMixin
from app.models.enums import TestStatus

class TestExecution(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "test_executions"

    test_case_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("test_cases.id"), index=True)
    test_set_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True), ForeignKey("test_sets.id"), nullable=True, index=True)
    executed_by: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)
    status: Mapped[TestStatus] = mapped_column(Enum(TestStatus), default=TestStatus.EXECUTING, index=True)
    started_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    finished_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    environment: Mapped[str | None] = mapped_column(String(255), nullable=True)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)

    test_case: Mapped["TestCase"] = relationship("TestCase", back_populates="test_executions")
    test_set: Mapped["TestSet"] = relationship("TestSet", back_populates="test_executions")
    execution_steps: Mapped[List["ExecutionStep"]] = relationship("ExecutionStep", back_populates="test_execution", cascade="all, delete-orphan")
    defects: Mapped[List["Defect"]] = relationship("Defect", back_populates="test_execution")

class ExecutionStep(Base, UUIDMixin):
    __tablename__ = "execution_steps"

    execution_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("test_executions.id"), index=True)
    test_step_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("test_steps.id"))
    status: Mapped[TestStatus] = mapped_column(Enum(TestStatus), default=TestStatus.EXECUTING)
    actual_result: Mapped[str | None] = mapped_column(Text, nullable=True)
    evidence_document_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True), ForeignKey("documents.id"), nullable=True)

    test_execution: Mapped["TestExecution"] = relationship("TestExecution", back_populates="execution_steps")
    test_step: Mapped["TestStep"] = relationship("TestStep")
