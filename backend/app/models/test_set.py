import uuid
from sqlalchemy import String, Text, ForeignKey, Table, Column
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Uuid as UUID
from typing import List
from app.models.base import Base, UUIDMixin, TimestampMixin

test_set_cases = Table(
    "test_set_cases",
    Base.metadata,
    Column("test_set_id", UUID(as_uuid=True), ForeignKey("test_sets.id"), primary_key=True),
    Column("test_case_id", UUID(as_uuid=True), ForeignKey("test_cases.id"), primary_key=True),
)

class TestSet(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "test_sets"

    project_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("projects.id"), index=True)
    name: Mapped[str] = mapped_column(String(255))
    description: Mapped[str | None] = mapped_column(Text, nullable=True)

    project: Mapped["Project"] = relationship("Project", back_populates="test_sets")
    test_cases: Mapped[List["TestCase"]] = relationship("TestCase", secondary=test_set_cases)
    test_executions: Mapped[List["TestExecution"]] = relationship("TestExecution", back_populates="test_set")
