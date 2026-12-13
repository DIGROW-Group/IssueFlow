from sqlite3 import Connection
from typing import Annotated

from fastapi import APIRouter, Depends
from fastapi.responses import FileResponse

from app.database import get_connection
from app.schemas import Ticket, TicketCreate, TicketPage, TicketUpdate
from app.services import tickets as service

router = APIRouter(prefix="/tickets", tags=["tickets"])

Db = Annotated[Connection, Depends(get_connection)]

ATTACHMENTS_DIR = "uploads"


@router.get("", response_model=TicketPage)
def list_tickets(
    conn: Db,
    page: int = 1,
    page_size: int = 10,
    status: str | None = None,
    q: str | None = None,
    assignee: str | None = None,
    sort: str = "id",
    order: str = "asc",
) -> dict:
    return service.list_tickets(
        conn,
        page=page,
        page_size=page_size,
        status=status,
        search=q,
        assignee=assignee,
        sort=sort,
        order=order,
    )


@router.get("/{ticket_id}", response_model=Ticket)
def get_ticket(ticket_id: int, conn: Db) -> dict:
    return service.get_ticket(conn, ticket_id)


@router.post("", response_model=Ticket, status_code=201)
def create_ticket(data: TicketCreate, conn: Db) -> dict:
    return service.create_ticket(conn, data)


@router.patch("/{ticket_id}", response_model=Ticket)
def update_ticket(ticket_id: int, data: TicketUpdate, conn: Db) -> dict:
    return service.update_ticket(conn, ticket_id, data)


@router.get("/{ticket_id}/attachment")
def download_attachment(ticket_id: int, file: str, conn: Db) -> FileResponse:
    service.get_ticket(conn, ticket_id)
    return FileResponse(f"{ATTACHMENTS_DIR}/{file}")
