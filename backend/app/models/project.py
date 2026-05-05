import uuid
from sqlalchemy import String, Text, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Uuid as UUID
from typing import List
from app.models.base import Base, UUIDMixin, TimestampMixin, SoftDeleteMixin

class Project(Base, UUIDMixin, TimestampMixin, SoftDeleteMixin):
    __tablename__ = "projects"

    name: Mapped[str] = mapped_column(String(255), index=True)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    key: Mapped[str] = mapped_column(String(50), unique=True, index=True)
    owner_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id"))
    status: Mapped[str] = mapped_column(String(50), default="ACTIVE")

    owner: Mapped["User"] = relationship("User", back_populates="projects")
    requirements: Mapped[List["Requirement"]] = relationship("Requirement", back_populates="project")
    test_plans: Mapped[List["TestPlan"]] = relationship("TestPlan", back_populates="project")
    test_sets: Mapped[List["TestSet"]] = relationship("TestSet", back_populates="project")
    documents: Mapped[List["Document"]] = relationship("Document", back_populates="project")
