from uuid import UUID

from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import raise_conflict, raise_not_found
from app.models.business import Business
from app.repositories.business import BusinessRepository
from app.schemas.business import BusinessCreate, BusinessResponse, BusinessUpdate


class BusinessService:
    def __init__(self, session: AsyncSession) -> None:
        self.repo = BusinessRepository(session)

    async def create(self, owner_id: UUID, data: BusinessCreate) -> BusinessResponse:
        """Crée une nouvelle entreprise pour l'utilisateur connecté."""
        business = Business(owner_id=owner_id, **data.model_dump())
        try:
            business = await self.repo.save(business)
        except IntegrityError:
            await self.repo.session.rollback()
            raise_conflict("Cette entreprise existe déjà")
        return BusinessResponse.model_validate(business)

    async def list(self, owner_id: UUID) -> list[BusinessResponse]:
        """Retourne toutes les entreprises de l'utilisateur connecté."""
        businesses = await self.repo.get_by_owner(owner_id)
        return [BusinessResponse.model_validate(b) for b in businesses]

    async def get(self, id: UUID, owner_id: UUID) -> BusinessResponse:
        """Retourne une entreprise par son ID."""
        business = await self.repo.get_by_id_and_owner(id, owner_id)
        if not business:
            raise_not_found("Entreprise introuvable")
        return BusinessResponse.model_validate(business)

    async def update(self, id: UUID, owner_id: UUID, data: BusinessUpdate) -> BusinessResponse:
        """Met à jour une entreprise."""
        business = await self.repo.get_by_id_and_owner(id, owner_id)
        if not business:
            raise_not_found("Entreprise introuvable")
        for field, value in data.model_dump(exclude_none=True).items():
            setattr(business, field, value)
        await self.repo.save(business)
        return BusinessResponse.model_validate(business)

    async def delete(self, id: UUID, owner_id: UUID) -> None:
        """Supprime logiquement une entreprise."""
        business = await self.repo.get_by_id_and_owner(id, owner_id)
        if not business:
            raise_not_found("Entreprise introuvable")
        await self.repo.soft_delete(business)
