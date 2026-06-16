from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.deps import get_current_user
from app.database.session import get_db
from app.models.user import User
from app.schemas.response import ok
from app.services.report import ReportService

router = APIRouter(prefix="/businesses/{business_id}/reports", tags=["Reports"])


@router.get("/summary", summary="Résumé financier global")
async def summary(business_id: UUID, db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    result = await ReportService(db).get_summary(business_id, user.id)
    return ok(data=result.model_dump())


@router.get("/monthly", summary="Rapport mensuel détaillé")
async def monthly(business_id: UUID, db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    result = await ReportService(db).get_monthly(business_id, user.id)
    return ok(data=result.model_dump())
