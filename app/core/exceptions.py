from fastapi import HTTPException, status


class AppException(HTTPException):
    pass


def raise_not_found(detail: str = "Resource not found") -> None:
    raise AppException(status_code=status.HTTP_404_NOT_FOUND, detail=detail)


def raise_conflict(detail: str = "Resource already exists") -> None:
    raise AppException(status_code=status.HTTP_409_CONFLICT, detail=detail)


def raise_unauthorized(detail: str = "Not authenticated") -> None:
    raise AppException(status_code=status.HTTP_401_UNAUTHORIZED, detail=detail)


def raise_forbidden(detail: str = "Permission denied") -> None:
    raise AppException(status_code=status.HTTP_403_FORBIDDEN, detail=detail)
