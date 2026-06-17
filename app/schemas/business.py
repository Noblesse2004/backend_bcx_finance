from pydantic import BaseModel
from uuid import UUID


class BusinessCreate(BaseModel):
    nom: str
    secteur: str | None = None
    ville: str | None = None


class BusinessUpdate(BaseModel):
    nom: str | None = None
    secteur: str | None = None
    ville: str | None = None


class BusinessResponse(BaseModel):
    id: UUID
    owner_id: UUID
    nom: str
    secteur: str | None
    ville: str | None

    model_config = {"from_attributes": True}
