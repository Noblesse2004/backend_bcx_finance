from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.session import get_db
from app.schemas.response import ok
from app.schemas.user import RefreshRequest, TokenResponse, UserLogin, UserRegister
from app.services.auth import AuthService

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/register", summary="Inscription")
async def register(data: UserRegister, db: AsyncSession = Depends(get_db)):
    tokens = await AuthService(db).register(data)
    return ok(data=tokens.model_dump(), message="Inscription réussie")


@router.post("/login", summary="Connexion")
async def login(data: UserLogin, db: AsyncSession = Depends(get_db)):
    tokens = await AuthService(db).login(data)
    return ok(data=tokens.model_dump(), message="Connexion réussie")


@router.post("/refresh", summary="Renouveler les tokens")
async def refresh(data: RefreshRequest, db: AsyncSession = Depends(get_db)):
    tokens = await AuthService(db).refresh(data.refresh_token)
    return ok(data=tokens.model_dump())
