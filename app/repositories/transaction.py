from decimal import Decimal
from uuid import UUID

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.transaction import Transaction
from app.repositories.base import BaseRepository


class TransactionRepository(BaseRepository[Transaction]):
    model = Transaction

    async def get_by_client_transaction_id(self, client_transaction_id: UUID) -> Transaction | None:
        result = await self.session.execute(
            select(Transaction).where(Transaction.client_transaction_id == client_transaction_id)
        )
        return result.scalar_one_or_none()

    async def get_by_client_transaction_id_for_update(self, client_transaction_id: UUID) -> Transaction | None:
        """Requête avec verrou pessimiste SELECT FOR UPDATE pour éviter les doublons concurrents."""
        result = await self.session.execute(
            select(Transaction)
            .where(Transaction.client_transaction_id == client_transaction_id)
            .with_for_update(skip_locked=False)
        )
        return result.scalar_one_or_none()

    async def get_by_business(
        self,
        business_id: UUID,
        type: str | None = None,
        skip: int = 0,
        limit: int = 20,
    ) -> list[Transaction]:
        query = select(Transaction).where(
            Transaction.business_id == business_id,
            Transaction.deleted_at.is_(None),
        )
        if type:
            query = query.where(Transaction.type == type)
        query = query.offset(skip).limit(limit).order_by(Transaction.transaction_date.desc())
        result = await self.session.execute(query)
        return list(result.scalars().all())

    async def get_by_id_and_business(self, id: UUID, business_id: UUID) -> Transaction | None:
        result = await self.session.execute(
            select(Transaction).where(
                Transaction.id == id,
                Transaction.business_id == business_id,
                Transaction.deleted_at.is_(None),
            )
        )
        return result.scalar_one_or_none()

    async def get_balance(self, business_id: UUID) -> dict:
        result = await self.session.execute(
            select(
                func.coalesce(func.sum(Transaction.amount).filter(Transaction.type == "income"), 0).label("revenus"),
                func.coalesce(func.sum(Transaction.amount).filter(Transaction.type == "expense"), 0).label("depenses"),
            ).where(Transaction.business_id == business_id, Transaction.deleted_at.is_(None))
        )
        row = result.one()
        return {"revenus": Decimal(row.revenus), "depenses": Decimal(row.depenses)}

    async def get_monthly_summary(self, business_id: UUID) -> list[dict]:
        result = await self.session.execute(
            select(
                func.to_char(Transaction.transaction_date, "YYYY-MM").label("periode"),
                func.coalesce(func.sum(Transaction.amount).filter(Transaction.type == "income"), 0).label("revenus"),
                func.coalesce(func.sum(Transaction.amount).filter(Transaction.type == "expense"), 0).label("depenses"),
            )
            .where(Transaction.business_id == business_id, Transaction.deleted_at.is_(None))
            .group_by("periode")
            .order_by("periode")
        )
        return [
            {"periode": row.periode, "revenus": Decimal(row.revenus), "depenses": Decimal(row.depenses)}
            for row in result.all()
        ]
