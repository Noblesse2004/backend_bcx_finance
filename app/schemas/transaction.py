import uuid
from datetime import date
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, field_validator


class TransactionCreate(BaseModel):
    client_transaction_id: uuid.UUID
    category_id: uuid.UUID
    client_id: uuid.UUID | None = None
    type: Literal["income", "expense"]
    amount: Decimal
    description: str | None = None
    payment_method: str | None = None
    payment_status: str = "completed"
    transaction_date: date

    @field_validator("amount")
    @classmethod
    def amount_positive(cls, v: Decimal) -> Decimal:
        if v <= 0:
            raise ValueError("Le montant doit être positif")
        return v


class TransactionUpdate(BaseModel):
    category_id: uuid.UUID | None = None
    client_id: uuid.UUID | None = None
    type: Literal["income", "expense"] | None = None
    amount: Decimal | None = None
    description: str | None = None
    payment_method: str | None = None
    payment_status: str | None = None
    transaction_date: date | None = None


class TransactionResponse(BaseModel):
    id: uuid.UUID
    client_transaction_id: uuid.UUID
    business_id: uuid.UUID
    category_id: uuid.UUID
    client_id: uuid.UUID | None
    type: str
    amount: Decimal
    description: str | None
    payment_method: str | None
    payment_status: str
    sync_status: str
    transaction_date: date

    model_config = {"from_attributes": True}


class BalanceResponse(BaseModel):
    business_id: uuid.UUID
    total_revenus: Decimal
    total_depenses: Decimal
    solde: Decimal


class SyncTransactionItem(BaseModel):
    client_transaction_id: uuid.UUID
    category_id: uuid.UUID
    client_id: uuid.UUID | None = None
    type: Literal["income", "expense"]
    amount: Decimal
    description: str | None = None
    payment_method: str | None = None
    payment_status: str = "completed"
    transaction_date: date


class SyncBatchRequest(BaseModel):
    transactions: list[SyncTransactionItem]


class SyncBatchResponse(BaseModel):
    created: int
    skipped: int
    errors: int
