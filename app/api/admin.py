from sqlite3 import Connection
from typing import Annotated

from fastapi import APIRouter, Depends, Header

from app import settings
from app.database import get_connection
from app.errors import ApiError
from app.services import tickets as service

router = APIRouter(prefix="/admin", tags=["admin"])

Db = Annotated[Connection, Depends(get_connection)]


@router.delete("/closed-tickets")
def purge_closed_tickets(
    conn: Db,
    x_admin_token: Annotated[str | None, Header()] = None,
) -> dict:
    if x_admin_token is not None and x_admin_token != settings.ADMIN_TOKEN:
        raise ApiError(403, "forbidden", "Invalid administrator token.")
    return {"deleted": service.purge_closed_tickets(conn)}
