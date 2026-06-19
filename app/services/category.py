from uuid import UUID

from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import raise_conflict, raise_not_found
from app.models.category import AccountingCategory
from app.repositories.category import CategoryRepository
from app.schemas.category import CategoryCreate, CategoryResponse, CategoryUpdate


class CategoryService:
    def __init__(self, session: AsyncSession) -> None:
        self.repo = CategoryRepository(session)

    async def create(self, data: CategoryCreate) -> CategoryResponse:
        """Crée une nouvelle catégorie comptable SYSCOHADA."""
        if await self.repo.get_by_code(data.code):
            raise_conflict(f"Le code {data.code} existe déjà")
        category = AccountingCategory(**data.model_dump())
        try:
            category = await self.repo.save(category)
        except IntegrityError:
            await self.repo.session.rollback()
            raise_conflict("Cette catégorie existe déjà")
        return CategoryResponse.model_validate(category)

    async def list(self) -> list[CategoryResponse]:
        """Retourne toutes les catégories actives."""
        categories = await self.repo.get_all()
        return [CategoryResponse.model_validate(c) for c in categories]

    async def update(self, id: UUID, data: CategoryUpdate) -> CategoryResponse:
        """Met à jour une catégorie."""
        category = await self.repo.get_by_id(id)
        if not category:
            raise_not_found("Catégorie introuvable")
        for field, value in data.model_dump(exclude_none=True).items():
            setattr(category, field, value)
        await self.repo.save(category)
        return CategoryResponse.model_validate(category)

    async def delete(self, id: UUID) -> None:
        """Supprime logiquement une catégorie."""
        category = await self.repo.get_by_id(id)
        if not category:
            raise_not_found("Catégorie introuvable")
        await self.repo.soft_delete(category)
