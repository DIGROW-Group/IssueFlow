import sqlite3

from fastapi.testclient import TestClient


def test_unexpected_errors_use_the_standard_format(tmp_path, monkeypatch):
    monkeypatch.setenv("ISSUEFLOW_DB", str(tmp_path / "test.db"))

    from app.main import create_app
    from app.repositories import tickets as repository

    def broken(*args, **kwargs):
        raise sqlite3.OperationalError("disk I/O error")

    monkeypatch.setattr(repository, "get_ticket", broken)

    with TestClient(create_app(), raise_server_exceptions=False) as client:
        response = client.get("/tickets/1")

    assert response.status_code == 500
    assert response.json()["error"]["code"] == "internal_error"
