from pydantic import BaseModel


class BusinessCreate(BaseModel):
    nom: str
    secteur: str | None = None
    ville: str | None = None


class BusinessUpdate(BaseModel):
    nom: str | None = None
    secteur: str | None = None
    ville: str | None = None


class BusinessResponse(BaseModel):
    id: str
    owner_id: str
    nom: str
    secteur: str | None
    ville: str | None

    model_config = {"from_attributes": True}
