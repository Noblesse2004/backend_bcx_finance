from typing import Literal
from pydantic import BaseModel


class CategoryCreate(BaseModel):
    code: str
    nom: str
    type: Literal["income", "expense"]


class CategoryUpdate(BaseModel):
    nom: str | None = None
    type: Literal["income", "expense"] | None = None


class CategoryResponse(BaseModel):
    id: str
    code: str
    nom: str
    type: str

    model_config = {"from_attributes": True}
