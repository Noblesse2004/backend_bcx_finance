import uuid

from sqlalchemy import ForeignKey, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.session import Base
from app.models.base import TimestampMixin, UUIDMixin


class Client(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "clients"

    business_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("businesses.id"), nullable=False)
    nom: Mapped[str] = mapped_column(String(150))
    telephone: Mapped[str | None] = mapped_column(String(20), nullable=True)

    business: Mapped["Business"] = relationship("Business", back_populates="clients")
    transactions: Mapped[list["Transaction"]] = relationship("Transaction", back_populates="client")
