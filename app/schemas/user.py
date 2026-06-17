from pydantic import BaseModel, EmailStr, field_validator
import re
from uuid import UUID


class UserRegister(BaseModel):
    nom: str
    telephone: str
    email: EmailStr | None = None
    password: str

    @field_validator("telephone")
    @classmethod
    def validate_telephone(cls, v: str) -> str:
        if not re.match(r"^\+?[0-9]{8,15}$", v):
            raise ValueError("Numéro de téléphone invalide")
        return v


class UserLogin(BaseModel):
    telephone: str
    password: str


class UserResponse(BaseModel):
    id: UUID
    nom: str
    telephone: str
    email: str | None

    model_config = {"from_attributes": True}


class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class RefreshRequest(BaseModel):
    refresh_token: str
