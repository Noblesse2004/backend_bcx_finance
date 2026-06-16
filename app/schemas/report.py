from decimal import Decimal
from pydantic import BaseModel


class ReportSummaryResponse(BaseModel):
    business_id: str
    total_revenus: Decimal
    total_depenses: Decimal
    benefice: Decimal


class MonthlyReportItem(BaseModel):
    periode: str
    revenus: Decimal
    depenses: Decimal
    benefice: Decimal


class MonthlyReportResponse(BaseModel):
    business_id: str
    items: list[MonthlyReportItem]
