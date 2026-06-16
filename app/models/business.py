import uuid

from sqlalchemy import ForeignKey, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.session import Base
from app.models.base import TimestampMixin, UUIDMixin


class Business(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "businesses"

    owner_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    nom: Mapped[str] = mapped_column(String(150))
    secteur: Mapped[str | None] = mapped_column(String(100), nullable=True)
    ville: Mapped[str | None] = mapped_column(String(100), nullable=True)

    owner: Mapped["User"] = relationship("User", back_populates="businesses")
    clients: Mapped[list["Client"]] = relationship("Client", back_populates="business")
    transactions: Mapped[list["Transaction"]] = relationship("Transaction", back_populates="business")
    reports: Mapped[list["Report"]] = relationship("Report", back_populates="business")
