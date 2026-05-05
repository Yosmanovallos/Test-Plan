import uuid
from sqlalchemy import String, Text, ForeignKey, Enum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Uuid as UUID
from app.models.base import Base, UUIDMixin, TimestampMixin
from app.models.enums import DefectSeverity, DefectStatus

class Defect(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "defects"

    test_execution_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("test_executions.id"), index=True)
    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    severity: Mapped[DefectSeverity] = mapped_column(Enum(DefectSeverity), default=DefectSeverity.MAJOR)
    status: Mapped[DefectStatus] = mapped_column(Enum(DefectStatus), default=DefectStatus.OPEN)
    external_url: Mapped[str | None] = mapped_column(String(500), nullable=True)

    test_execution: Mapped["TestExecution"] = relationship("TestExecution", back_populates="defects")
