from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.deps import get_current_user
from app.database.session import get_db
from app.models.user import User
from app.schemas.category import CategoryCreate, CategoryUpdate
from app.schemas.response import ok
from app.services.category import CategoryService

router = APIRouter(prefix="/categories", tags=["Categories"])


@router.post("", summary="Créer une catégorie SYSCOHADA")
async def create(data: CategoryCreate, db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    result = await CategoryService(db).create(data)
    return ok(data=result.model_dump(), message="Catégorie créée")


@router.get("", summary="Lister les catégories")
async def list_categories(db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    result = await CategoryService(db).list()
    return ok(data=[r.model_dump() for r in result])


@router.put("/{id}", summary="Modifier une catégorie")
async def update(id: UUID, data: CategoryUpdate, db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    result = await CategoryService(db).update(id, data)
    return ok(data=result.model_dump(), message="Catégorie mise à jour")


@router.delete("/{id}", summary="Supprimer une catégorie")
async def delete(id: UUID, db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    await CategoryService(db).delete(id)
    return ok(message="Catégorie supprimée")
