from typing import Any, Generic, TypeVar

from pydantic import BaseModel

T = TypeVar("T")


class APIResponse(BaseModel, Generic[T]):
    success: bool = True
    message: str = ""
    data: T | None = None


def ok(data: Any = None, message: str = "") -> dict:
    return {"success": True, "message": message, "data": data}
