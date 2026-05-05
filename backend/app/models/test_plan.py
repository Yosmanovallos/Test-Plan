import uuid
from sqlalchemy import String, Text, ForeignKey, Boolean, Enum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Uuid as UUID
from typing import List
from app.models.base import Base, UUIDMixin, TimestampMixin, SoftDeleteMixin
from app.models.enums import TestStatus

class TestPlan(Base, UUIDMixin, TimestampMixin, SoftDeleteMixin):
    __tablename__ = "test_plans"

    project_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("projects.id"), index=True)
    name: Mapped[str] = mapped_column(String(255), index=True)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    version: Mapped[str] = mapped_column(String(50), default="1.0")
    status: Mapped[TestStatus] = mapped_column(Enum(TestStatus), default=TestStatus.DRAFT, index=True)
    ai_generated: Mapped[bool] = mapped_column(Boolean, default=False)
    ai_model_used: Mapped[str | None] = mapped_column(String(255), nullable=True)

    project: Mapped["Project"] = relationship("Project", back_populates="test_plans")
    test_cases: Mapped[List["TestCase"]] = relationship("TestCase", back_populates="test_plan")
