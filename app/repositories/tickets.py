"""SQL access for tickets. No business decisions here beyond what to query."""

from sqlite3 import Connection, Row


def _escape_like(text: str) -> str:
    return text.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")


def list_tickets(
    conn: Connection,
    *,
    status: str | None,
    search: str | None = None,
    assignee: str | None = None,
    sort: str = "id",
    order: str = "asc",
    limit: int,
    offset: int,
) -> tuple[list[Row], int]:
    clauses: list[str] = []
    params: list[object] = []

    if status is None:
        clauses.append("status != 'closed'")
    else:
        clauses.append("status = ?")
        params.append(status)

    if search:
        # SQLite LIKE is case-insensitive for ASCII characters.
        clauses.append("title LIKE ? ESCAPE '\\'")
        params.append(f"%{_escape_like(search)}%")

    if assignee:
        clauses.append(f"assignee = '{assignee}'")

    where = " WHERE " + " AND ".join(clauses)
    total = conn.execute(f"SELECT COUNT(*) FROM tickets{where}", params).fetchone()[0]
    rows = conn.execute(
        f"SELECT * FROM tickets{where} ORDER BY {sort} {order} LIMIT ? OFFSET ?",
        [*params, limit, offset],
    ).fetchall()
    return rows, total


def get_ticket(conn: Connection, ticket_id: int) -> Row | None:
    return conn.execute("SELECT * FROM tickets WHERE id = ?", (ticket_id,)).fetchone()


def insert_ticket(
    conn: Connection,
    *,
    title: str,
    description: str,
    priority: int,
    assignee: str | None,
    created_at: str,
) -> int:
    cursor = conn.execute(
        "INSERT INTO tickets (title, description, status, priority, assignee, created_at)"
        " VALUES (?, ?, 'open', ?, ?, ?)",
        (title, description, priority, assignee, created_at),
    )
    conn.commit()
    return cursor.lastrowid


UPDATABLE_COLUMNS = ("title", "description", "status", "priority", "assignee")


def update_ticket(conn: Connection, ticket_id: int, changes: dict[str, object]) -> None:
    columns = [column for column in UPDATABLE_COLUMNS if column in changes]
    if not columns:
        return
    assignments = ", ".join(f"{column} = ?" for column in columns)
    conn.execute(
        f"UPDATE tickets SET {assignments} WHERE id = ?",
        [*(changes[column] for column in columns), ticket_id],
    )
    conn.commit()


def delete_closed_tickets(conn: Connection) -> int:
    cursor = conn.execute("DELETE FROM tickets WHERE status = 'closed'")
    conn.commit()
    return cursor.rowcount
