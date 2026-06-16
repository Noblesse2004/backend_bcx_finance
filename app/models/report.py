import uuid
from datetime import date, datetime
from decimal import Decimal

from sqlalchemy import Date, DateTime, ForeignKey, Numeric, String, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.session import Base
from app.models.base import TimestampMixin, UUIDMixin


class Report(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "reports"

    business_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("businesses.id"), nullable=False)
    periode: Mapped[str] = mapped_column(String(20))  # ex: 2025-01
    revenus: Mapped[Decimal] = mapped_column(Numeric(15, 2), default=0)
    depenses: Mapped[Decimal] = mapped_column(Numeric(15, 2), default=0)
    benefice: Mapped[Decimal] = mapped_column(Numeric(15, 2), default=0)
    generated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    business: Mapped["Business"] = relationship("Business", back_populates="reports")
