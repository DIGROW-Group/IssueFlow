import os
import sqlite3
from collections.abc import Iterator
from pathlib import Path

DEFAULT_DB_PATH = Path(__file__).resolve().parent.parent / "issueflow.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS tickets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT NOT NULL DEFAULT '',
    status TEXT NOT NULL DEFAULT 'open',
    priority INTEGER NOT NULL DEFAULT 2,
    assignee TEXT,
    created_at TEXT NOT NULL
)
"""


def get_db_path() -> str:
    return os.environ.get("ISSUEFLOW_DB", str(DEFAULT_DB_PATH))


def connect() -> sqlite3.Connection:
    conn = sqlite3.connect(get_db_path(), check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(seed: bool = True) -> None:
    """Create the schema and load the sample tickets into an empty database."""
    from app.seed import SEED_TICKETS

    conn = connect()
    try:
        conn.execute(SCHEMA)
        empty = conn.execute("SELECT COUNT(*) FROM tickets").fetchone()[0] == 0
        if seed and empty:
            conn.executemany(
                "INSERT INTO tickets (title, description, status, priority, assignee, created_at)"
                " VALUES (?, ?, ?, ?, ?, ?)",
                SEED_TICKETS,
            )
        conn.commit()
    finally:
        conn.close()


def get_connection() -> Iterator[sqlite3.Connection]:
    """FastAPI dependency: one connection per request."""
    conn = connect()
    try:
        yield conn
    finally:
        conn.close()
