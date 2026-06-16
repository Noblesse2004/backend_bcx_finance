from fastapi import APIRouter, Depends

from app.core.deps import get_current_user
from app.models.user import User
from app.schemas.response import ok
from app.schemas.user import UserResponse

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/me", summary="Profil utilisateur connecté")
async def me(current_user: User = Depends(get_current_user)):
    return ok(data=UserResponse.model_validate(current_user).model_dump())
