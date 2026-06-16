from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.category import AccountingCategory
from app.repositories.base import BaseRepository


class CategoryRepository(BaseRepository[AccountingCategory]):
    model = AccountingCategory

    async def get_by_code(self, code: str) -> AccountingCategory | None:
        result = await self.session.execute(
            select(AccountingCategory).where(AccountingCategory.code == code, AccountingCategory.deleted_at.is_(None))
        )
        return result.scalar_one_or_none()
