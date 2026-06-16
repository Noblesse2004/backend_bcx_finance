from pydantic import BaseModel


class ClientCreate(BaseModel):
    nom: str
    telephone: str | None = None


class ClientUpdate(BaseModel):
    nom: str | None = None
    telephone: str | None = None


class ClientResponse(BaseModel):
    id: str
    business_id: str
    nom: str
    telephone: str | None

    model_config = {"from_attributes": True}
