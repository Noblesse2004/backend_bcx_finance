from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.deps import get_current_user
from app.database.session import get_db
from app.models.user import User
from app.schemas.business import BusinessCreate, BusinessUpdate
from app.schemas.response import ok
from app.services.business import BusinessService

router = APIRouter(prefix="/businesses", tags=["Businesses"])


@router.post("", summary="Créer une entreprise")
async def create(data: BusinessCreate, db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    result = await BusinessService(db).create(user.id, data)
    return ok(data=result.model_dump(), message="Entreprise créée")


@router.get("", summary="Lister mes entreprises")
async def list_businesses(db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    result = await BusinessService(db).list(user.id)
    return ok(data=[r.model_dump() for r in result])


@router.get("/{id}", summary="Détail d'une entreprise")
async def get(id: UUID, db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    result = await BusinessService(db).get(id, user.id)
    return ok(data=result.model_dump())


@router.put("/{id}", summary="Modifier une entreprise")
async def update(id: UUID, data: BusinessUpdate, db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    result = await BusinessService(db).update(id, user.id, data)
    return ok(data=result.model_dump(), message="Entreprise mise à jour")


@router.delete("/{id}", summary="Supprimer une entreprise")
async def delete(id: UUID, db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    await BusinessService(db).delete(id, user.id)
    return ok(message="Entreprise supprimée")
