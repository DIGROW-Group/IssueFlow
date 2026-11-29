from sqlite3 import Connection
from typing import Annotated

from fastapi import APIRouter, Depends

from app.database import get_connection
from app.domain import PRIORITY_VALUES
from app.legacy.errors import legacy_error

router = APIRouter(prefix="/v0", tags=["v0"])


@router.get("/tickets")
def list_tickets_v0(
    conn: Annotated[Connection, Depends(get_connection)],
    status: str | None = None,
    priority: str | None = None,
):
    tickets = [dict(row) for row in conn.execute("SELECT * FROM tickets").fetchall()]

    if status:
        tickets = [ticket for ticket in tickets if ticket["status"] == status]

    if priority:
        if priority not in PRIORITY_VALUES:
            return legacy_error(400, "bad priority")
        tickets = [ticket for ticket in tickets if ticket["priority"] == PRIORITY_VALUES[priority]]

    return tickets
