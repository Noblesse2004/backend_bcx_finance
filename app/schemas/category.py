from typing import Literal
from pydantic import BaseModel
from uuid import UUID


class CategoryCreate(BaseModel):
    code: str
    nom: str
    type: Literal["income", "expense"]


class CategoryUpdate(BaseModel):
    nom: str | None = None
    type: Literal["income", "expense"] | None = None


class CategoryResponse(BaseModel):
    id: UUID
    code: str
    nom: str
    type: str

    model_config = {"from_attributes": True}
