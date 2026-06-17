from pydantic import BaseModel
from uuid import UUID


class ClientCreate(BaseModel):
    nom: str
    telephone: str | None = None


class ClientUpdate(BaseModel):
    nom: str | None = None
    telephone: str | None = None


class ClientResponse(BaseModel):
    id: UUID
    business_id: UUID
    nom: str
    telephone: str | None

    model_config = {"from_attributes": True}
