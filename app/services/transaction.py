from decimal import Decimal
from uuid import UUID

from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import raise_conflict, raise_not_found
from app.models.transaction import Transaction
from app.repositories.business import BusinessRepository
from app.repositories.transaction import TransactionRepository
from app.schemas.transaction import (
    BalanceResponse,
    SyncBatchRequest,
    SyncBatchResponse,
    TransactionCreate,
    TransactionResponse,
    TransactionUpdate,
)


class TransactionService:
    def __init__(self, session: AsyncSession) -> None:
        self.repo = TransactionRepository(session)
        self.business_repo = BusinessRepository(session)

    async def create(self, business_id: UUID, owner_id: UUID, data: TransactionCreate) -> TransactionResponse:
        """Crée une transaction avec vérification d'idempotence via client_transaction_id."""
        await self._assert_business_owned(business_id, owner_id)
        existing = await self.repo.get_by_client_transaction_id(data.client_transaction_id)
        if existing:
            return TransactionResponse.model_validate(existing)
        transaction = Transaction(
            business_id=business_id,
            sync_status="synced",
            **data.model_dump(),
        )
        try:
            transaction = await self.repo.save(transaction)
        except IntegrityError:
            await self.repo.session.rollback()
            raise_conflict("Cette transaction existe déjà")
        return TransactionResponse.model_validate(transaction)

    async def list(
        self, business_id: UUID, owner_id: UUID, type: str | None = None, skip: int = 0, limit: int = 20
    ) -> list[TransactionResponse]:
        """Liste les transactions d'une entreprise avec filtres et pagination."""
        await self._assert_business_owned(business_id, owner_id)
        transactions = await self.repo.get_by_business(business_id, type=type, skip=skip, limit=limit)
        return [TransactionResponse.model_validate(t) for t in transactions]

    async def get(self, id: UUID, business_id: UUID, owner_id: UUID) -> TransactionResponse:
        """Retourne une transaction par ID."""
        await self._assert_business_owned(business_id, owner_id)
        transaction = await self.repo.get_by_id_and_business(id, business_id)
        if not transaction:
            raise_not_found("Transaction introuvable")
        return TransactionResponse.model_validate(transaction)

    async def update(self, id: UUID, business_id: UUID, owner_id: UUID, data: TransactionUpdate) -> TransactionResponse:
        """Met à jour une transaction."""
        await self._assert_business_owned(business_id, owner_id)
        transaction = await self.repo.get_by_id_and_business(id, business_id)
        if not transaction:
            raise_not_found("Transaction introuvable")
        for field, value in data.model_dump(exclude_none=True).items():
            setattr(transaction, field, value)
        await self.repo.save(transaction)
        return TransactionResponse.model_validate(transaction)

    async def delete(self, id: UUID, business_id: UUID, owner_id: UUID) -> None:
        """Supprime logiquement une transaction."""
        await self._assert_business_owned(business_id, owner_id)
        transaction = await self.repo.get_by_id_and_business(id, business_id)
        if not transaction:
            raise_not_found("Transaction introuvable")
        await self.repo.soft_delete(transaction)

    async def get_balance(self, business_id: UUID, owner_id: UUID) -> BalanceResponse:
        """Calcule dynamiquement le solde d'une entreprise."""
        await self._assert_business_owned(business_id, owner_id)
        data = await self.repo.get_balance(business_id)
        return BalanceResponse(
            business_id=str(business_id),
            total_revenus=data["revenus"],
            total_depenses=data["depenses"],
            solde=data["revenus"] - data["depenses"],
        )

    async def sync_batch(self, business_id: UUID, owner_id: UUID, payload: SyncBatchRequest) -> SyncBatchResponse:
        """Synchronise un lot de transactions en mode idempotent.

        Chaque transaction est traitée dans un savepoint isolé.
        """
        await self._assert_business_owned(business_id, owner_id)
        created = skipped = errors = 0

        for item in payload.transactions:
            existing = await self.repo.get_by_client_transaction_id(
                item.client_transaction_id
            )
            if existing:
                skipped += 1
                continue

            try:
                # Isolation de l'insertion dans un SAVEPOINT
                async with self.repo.session.begin_nested():
                    transaction = Transaction(
                        business_id=business_id,
                        sync_status="synced",
                        **item.model_dump(),
                    )
                    await self.repo.save(transaction)
                    created += 1
            except IntegrityError:
                # Doublon concurrent : la transaction existe déjà
                skipped += 1
            except Exception:
                # Autre erreur, on l'isole et on continue
                errors += 1

        return SyncBatchResponse(created=created, skipped=skipped, errors=errors)

    async def _assert_business_owned(self, business_id: UUID, owner_id: UUID) -> None:
        business = await self.business_repo.get_by_id_and_owner(business_id, owner_id)
        if not business:
            raise_not_found("Entreprise introuvable")
