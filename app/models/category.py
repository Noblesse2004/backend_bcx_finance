from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.session import Base
from app.models.base import TimestampMixin, UUIDMixin


class AccountingCategory(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "accounting_categories"

    code: Mapped[str] = mapped_column(String(20), unique=True, index=True)
    nom: Mapped[str] = mapped_column(String(150))
    type: Mapped[str] = mapped_column(String(20))  # income | expense

    transactions: Mapped[list["Transaction"]] = relationship("Transaction", back_populates="category")
