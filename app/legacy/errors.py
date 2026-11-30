from fastapi.responses import JSONResponse


def legacy_error(status_code: int, message: str) -> JSONResponse:
    """Build an error response."""
    return JSONResponse(status_code=status_code, content={"detail": message})
