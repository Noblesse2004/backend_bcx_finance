from uuid import UUID

from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import raise_conflict, raise_not_found
from app.models.client import Client
from app.repositories.business import BusinessRepository
from app.repositories.client import ClientRepository
from app.schemas.client import ClientCreate, ClientResponse, ClientUpdate


class ClientService:
    def __init__(self, session: AsyncSession) -> None:
        self.repo = ClientRepository(session)
        self.business_repo = BusinessRepository(session)

    async def create(self, business_id: UUID, owner_id: UUID, data: ClientCreate) -> ClientResponse:
        """Crée un client pour une entreprise."""
        await self._assert_business_owned(business_id, owner_id)
        client = Client(business_id=business_id, **data.model_dump())
        try:
            client = await self.repo.save(client)
        except IntegrityError:
            await self.repo.session.rollback()
            raise_conflict("Ce client existe déjà")
        return ClientResponse.model_validate(client)

    async def list(self, business_id: UUID, owner_id: UUID) -> list[ClientResponse]:
        """Liste les clients d'une entreprise."""
        await self._assert_business_owned(business_id, owner_id)
        clients = await self.repo.get_by_business(business_id)
        return [ClientResponse.model_validate(c) for c in clients]

    async def get(self, id: UUID, business_id: UUID, owner_id: UUID) -> ClientResponse:
        """Retourne un client par ID."""
        await self._assert_business_owned(business_id, owner_id)
        client = await self.repo.get_by_id_and_business(id, business_id)
        if not client:
            raise_not_found("Client introuvable")
        return ClientResponse.model_validate(client)

    async def update(self, id: UUID, business_id: UUID, owner_id: UUID, data: ClientUpdate) -> ClientResponse:
        """Met à jour un client."""
        await self._assert_business_owned(business_id, owner_id)
        client = await self.repo.get_by_id_and_business(id, business_id)
        if not client:
            raise_not_found("Client introuvable")
        for field, value in data.model_dump(exclude_none=True).items():
            setattr(client, field, value)
        await self.repo.save(client)
        return ClientResponse.model_validate(client)

    async def delete(self, id: UUID, business_id: UUID, owner_id: UUID) -> None:
        """Supprime logiquement un client."""
        await self._assert_business_owned(business_id, owner_id)
        client = await self.repo.get_by_id_and_business(id, business_id)
        if not client:
            raise_not_found("Client introuvable")
        await self.repo.soft_delete(client)

    async def _assert_business_owned(self, business_id: UUID, owner_id: UUID) -> None:
        business = await self.business_repo.get_by_id_and_owner(business_id, owner_id)
        if not business:
            raise_not_found("Entreprise introuvable")
