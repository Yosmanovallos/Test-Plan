import uuid
from sqlalchemy import String, Text, ForeignKey, Enum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Uuid as UUID
from typing import List
from app.models.base import Base, UUIDMixin, TimestampMixin
from app.models.enums import Priority

class Requirement(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "requirements"

    project_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("projects.id"), index=True)
    external_id: Mapped[str | None] = mapped_column(String(255), nullable=True)
    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    priority: Mapped[Priority] = mapped_column(Enum(Priority), default=Priority.MEDIUM)

    project: Mapped["Project"] = relationship("Project", back_populates="requirements")
    test_cases: Mapped[List["TestCase"]] = relationship("TestCase", back_populates="requirement")
