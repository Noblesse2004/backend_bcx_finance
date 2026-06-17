from decimal import Decimal
from pydantic import BaseModel
from uuid import UUID


class ReportSummaryResponse(BaseModel):
    business_id: UUID
    total_revenus: Decimal
    total_depenses: Decimal
    benefice: Decimal


class MonthlyReportItem(BaseModel):
    periode: str
    revenus: Decimal
    depenses: Decimal
    benefice: Decimal


class MonthlyReportResponse(BaseModel):
    business_id: UUID
    items: list[MonthlyReportItem]
