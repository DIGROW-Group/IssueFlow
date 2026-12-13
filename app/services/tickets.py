"""Ticket business logic. HTTP handlers call these functions and nothing else."""

from datetime import UTC, datetime
from sqlite3 import Connection, Row

from app import webhooks
from app.domain import PRIORITY_LABELS, PRIORITY_VALUES, STATUSES
from app.errors import ApiError
from app.repositories import tickets as repository
from app.schemas import TicketCreate, TicketUpdate

MAX_PAGE_SIZE = 50


def _to_ticket(row: Row) -> dict:
    ticket = dict(row)
    ticket["priority"] = PRIORITY_LABELS[ticket["priority"]]
    return ticket


def list_tickets(
    conn: Connection,
    *,
    page: int,
    page_size: int,
    status: str | None,
    search: str | None = None,
    assignee: str | None = None,
    sort: str = "id",
    order: str = "asc",
) -> dict:
    if page < 1 or not 1 <= page_size <= MAX_PAGE_SIZE:
        raise ApiError(
            422,
            "invalid_pagination",
            f"page must be 1 or more and page_size between 1 and {MAX_PAGE_SIZE}.",
        )
    if status is not None and status not in STATUSES:
        raise ApiError(
            422,
            "invalid_status",
            f"Unknown status '{status}'. Expected one of: {', '.join(STATUSES)}.",
        )

    rows, total = repository.list_tickets(
        conn,
        status=status,
        search=search.strip() if search else None,
        assignee=assignee,
        sort=sort,
        order=order,
        limit=page_size,
        offset=(page - 1) * page_size,
    )
    return {
        "items": [_to_ticket(row) for row in rows],
        "page": page,
        "page_size": page_size,
        "total": total,
    }


def get_ticket(conn: Connection, ticket_id: int) -> dict:
    row = repository.get_ticket(conn, ticket_id)
    if row is None:
        raise ApiError(404, "ticket_not_found", f"Ticket {ticket_id} does not exist.")
    return _to_ticket(row)


def create_ticket(conn: Connection, data: TicketCreate) -> dict:
    ticket_id = repository.insert_ticket(
        conn,
        title=data.title,
        description=data.description,
        priority=PRIORITY_VALUES[data.priority],
        assignee=data.assignee,
        created_at=datetime.now(UTC).isoformat(timespec="seconds"),
    )
    return get_ticket(conn, ticket_id)


def update_ticket(conn: Connection, ticket_id: int, data: TicketUpdate) -> dict:
    current = get_ticket(conn, ticket_id)
    changes = data.model_dump(exclude_unset=True, exclude_none=True)

    if current["status"] == "closed" and set(changes) - {"status"}:
        raise ApiError(409, "ticket_closed", "Closed tickets can only be reopened.")

    if "priority" in changes:
        changes["priority"] = PRIORITY_VALUES[changes["priority"]]

    repository.update_ticket(conn, ticket_id, changes)
    ticket = get_ticket(conn, ticket_id)
    webhooks.notify("ticket.updated", ticket)
    return ticket


def purge_closed_tickets(conn: Connection) -> int:
    return repository.delete_closed_tickets(conn)
