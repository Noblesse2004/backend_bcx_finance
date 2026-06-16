from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.deps import get_current_user
from app.database.session import get_db
from app.models.user import User
from app.schemas.client import ClientCreate, ClientUpdate
from app.schemas.response import ok
from app.services.client import ClientService

router = APIRouter(prefix="/businesses/{business_id}/clients", tags=["Clients"])


@router.post("", summary="Créer un client")
async def create(business_id: UUID, data: ClientCreate, db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    result = await ClientService(db).create(business_id, user.id, data)
    return ok(data=result.model_dump(), message="Client créé")


@router.get("", summary="Lister les clients")
async def list_clients(business_id: UUID, db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    result = await ClientService(db).list(business_id, user.id)
    return ok(data=[r.model_dump() for r in result])


@router.get("/{id}", summary="Détail d'un client")
async def get(business_id: UUID, id: UUID, db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    result = await ClientService(db).get(id, business_id, user.id)
    return ok(data=result.model_dump())


@router.put("/{id}", summary="Modifier un client")
async def update(business_id: UUID, id: UUID, data: ClientUpdate, db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    result = await ClientService(db).update(id, business_id, user.id, data)
    return ok(data=result.model_dump(), message="Client mis à jour")


@router.delete("/{id}", summary="Supprimer un client")
async def delete(business_id: UUID, id: UUID, db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    await ClientService(db).delete(id, business_id, user.id)
    return ok(message="Client supprimé")
