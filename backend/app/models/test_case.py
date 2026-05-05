import uuid
from sqlalchemy import String, Text, ForeignKey, Boolean, Enum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Uuid as UUID
from typing import List
from app.models.base import Base, UUIDMixin, TimestampMixin, SoftDeleteMixin
from app.models.enums import TestStatus, TestCaseType, Priority

class TestCase(Base, UUIDMixin, TimestampMixin, SoftDeleteMixin):
    __tablename__ = "test_cases"

    test_plan_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("test_plans.id"), index=True)
    requirement_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True), ForeignKey("requirements.id"), nullable=True)
    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    preconditions: Mapped[str | None] = mapped_column(Text, nullable=True)
    type: Mapped[TestCaseType] = mapped_column(Enum(TestCaseType), default=TestCaseType.MANUAL)
    priority: Mapped[Priority] = mapped_column(Enum(Priority), default=Priority.MEDIUM)
    status: Mapped[TestStatus] = mapped_column(Enum(TestStatus), default=TestStatus.DRAFT, index=True)
    ai_generated: Mapped[bool] = mapped_column(Boolean, default=False)

    test_plan: Mapped["TestPlan"] = relationship("TestPlan", back_populates="test_cases")
    requirement: Mapped["Requirement"] = relationship("Requirement", back_populates="test_cases")
    test_steps: Mapped[List["TestStep"]] = relationship("TestStep", back_populates="test_case", cascade="all, delete-orphan")
    test_executions: Mapped[List["TestExecution"]] = relationship("TestExecution", back_populates="test_case")
