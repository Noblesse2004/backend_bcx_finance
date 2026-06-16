from decimal import Decimal
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import raise_not_found
from app.repositories.business import BusinessRepository
from app.repositories.transaction import TransactionRepository
from app.schemas.report import MonthlyReportItem, MonthlyReportResponse, ReportSummaryResponse


class ReportService:
    def __init__(self, session: AsyncSession) -> None:
        self.repo = TransactionRepository(session)
        self.business_repo = BusinessRepository(session)

    async def get_summary(self, business_id: UUID, owner_id: UUID) -> ReportSummaryResponse:
        """Retourne le résumé financier global d'une entreprise."""
        await self._assert_business_owned(business_id, owner_id)
        data = await self.repo.get_balance(business_id)
        return ReportSummaryResponse(
            business_id=str(business_id),
            total_revenus=data["revenus"],
            total_depenses=data["depenses"],
            benefice=data["revenus"] - data["depenses"],
        )

    async def get_monthly(self, business_id: UUID, owner_id: UUID) -> MonthlyReportResponse:
        """Retourne le rapport mensuel détaillé d'une entreprise."""
        await self._assert_business_owned(business_id, owner_id)
        rows = await self.repo.get_monthly_summary(business_id)
        items = [
            MonthlyReportItem(
                periode=row["periode"],
                revenus=row["revenus"],
                depenses=row["depenses"],
                benefice=row["revenus"] - row["depenses"],
            )
            for row in rows
        ]
        return MonthlyReportResponse(business_id=str(business_id), items=items)

    async def _assert_business_owned(self, business_id: UUID, owner_id: UUID) -> None:
        business = await self.business_repo.get_by_id_and_owner(business_id, owner_id)
        if not business:
            raise_not_found("Entreprise introuvable")
