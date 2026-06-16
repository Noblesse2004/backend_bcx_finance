from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.client import Client
from app.repositories.base import BaseRepository


class ClientRepository(BaseRepository[Client]):
    model = Client

    async def get_by_business(self, business_id: UUID) -> list[Client]:
        result = await self.session.execute(
            select(Client).where(Client.business_id == business_id, Client.deleted_at.is_(None))
        )
        return list(result.scalars().all())

    async def get_by_id_and_business(self, id: UUID, business_id: UUID) -> Client | None:
        result = await self.session.execute(
            select(Client).where(Client.id == id, Client.business_id == business_id, Client.deleted_at.is_(None))
        )
        return result.scalar_one_or_none()
