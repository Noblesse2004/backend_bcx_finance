from uuid import UUID

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.deps import get_current_user
from app.database.session import get_db
from app.models.user import User
from app.schemas.response import ok
from app.schemas.transaction import SyncBatchRequest, TransactionCreate, TransactionUpdate
from app.services.transaction import TransactionService

router = APIRouter(prefix="/businesses/{business_id}", tags=["Transactions"])


@router.post("/transactions", summary="Créer une transaction")
async def create(business_id: UUID, data: TransactionCreate, db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    result = await TransactionService(db).create(business_id, user.id, data)
    return ok(data=result.model_dump(), message="Transaction créée")


@router.get("/transactions", summary="Lister les transactions")
async def list_transactions(
    business_id: UUID,
    type: str | None = Query(None),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    result = await TransactionService(db).list(business_id, user.id, type=type, skip=skip, limit=limit)
    return ok(data=[r.model_dump() for r in result])


@router.get("/transactions/balance", summary="Calculer le solde")
async def get_balance(business_id: UUID, db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    result = await TransactionService(db).get_balance(business_id, user.id)
    return ok(data=result.model_dump())


@router.get("/transactions/{id}", summary="Détail d'une transaction")
async def get(business_id: UUID, id: UUID, db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    result = await TransactionService(db).get(id, business_id, user.id)
    return ok(data=result.model_dump())


@router.put("/transactions/{id}", summary="Modifier une transaction")
async def update(business_id: UUID, id: UUID, data: TransactionUpdate, db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    result = await TransactionService(db).update(id, business_id, user.id, data)
    return ok(data=result.model_dump(), message="Transaction mise à jour")


@router.delete("/transactions/{id}", summary="Supprimer une transaction")
async def delete(business_id: UUID, id: UUID, db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    await TransactionService(db).delete(id, business_id, user.id)
    return ok(message="Transaction supprimée")


@router.post("/sync/transactions", summary="Synchronisation batch")
async def sync(business_id: UUID, data: SyncBatchRequest, db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    result = await TransactionService(db).sync_batch(business_id, user.id, data)
    return ok(data=result.model_dump(), message="Synchronisation terminée")
