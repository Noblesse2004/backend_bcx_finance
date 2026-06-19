from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import raise_conflict, raise_unauthorized
from app.core.security import (
    create_access_token,
    create_refresh_token,
    decode_token,
    hash_password,
    verify_password,
)
from app.models.user import User
from app.repositories.user import UserRepository
from app.schemas.user import TokenResponse, UserLogin, UserRegister


class AuthService:
    def __init__(self, session: AsyncSession) -> None:
        self.repo = UserRepository(session)

    async def register(self, data: UserRegister) -> TokenResponse:
        """Enregistre un nouvel utilisateur et retourne les tokens JWT."""
        if await self.repo.get_by_telephone(data.telephone):
            raise_conflict("Ce numéro de téléphone est déjà utilisé")
        if data.email and await self.repo.get_by_email(data.email):
            raise_conflict("Cet email est déjà utilisé")

        user = User(
            nom=data.nom,
            telephone=data.telephone,
            email=data.email,
            password_hash=hash_password(data.password),
        )
        try:
            user = await self.repo.save(user)
        except IntegrityError:
            await self.repo.session.rollback()
            raise_conflict("Un utilisateur avec ces informations existe déjà")
        return self._build_tokens(user)

    async def login(self, data: UserLogin) -> TokenResponse:
        """Authentifie un utilisateur et retourne les tokens JWT."""
        user = await self.repo.get_by_telephone(data.telephone)
        if not user or not verify_password(data.password, user.password_hash):
            raise_unauthorized("Identifiants incorrects")
        return self._build_tokens(user)

    async def refresh(self, refresh_token: str) -> TokenResponse:
        """Renouvelle les tokens à partir d'un refresh token valide."""
        payload = decode_token(refresh_token)
        if not payload or payload.get("type") != "refresh":
            raise_unauthorized("Refresh token invalide")
        user = await self.repo.get_by_id(payload["sub"])
        if not user:
            raise_unauthorized("Utilisateur introuvable")
        return self._build_tokens(user)

    def _build_tokens(self, user: User) -> TokenResponse:
        return TokenResponse(
            access_token=create_access_token(str(user.id)),
            refresh_token=create_refresh_token(str(user.id)),
        )
