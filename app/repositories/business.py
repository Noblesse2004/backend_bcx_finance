from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.business import Business
from app.repositories.base import BaseRepository


class BusinessRepository(BaseRepository[Business]):
    model = Business

    async def get_by_owner(self, owner_id: UUID) -> list[Business]:
        result = await self.session.execute(
            select(Business).where(Business.owner_id == owner_id, Business.deleted_at.is_(None))
        )
        return list(result.scalars().all())

    async def get_by_id_and_owner(self, id: UUID, owner_id: UUID) -> Business | None:
        result = await self.session.execute(
            select(Business).where(Business.id == id, Business.owner_id == owner_id, Business.deleted_at.is_(None))
        )
        return result.scalar_one_or_none()
