import pytest
from fastapi.testclient import TestClient


@pytest.fixture
def client(tmp_path, monkeypatch):
    """A test client backed by a fresh database seeded with the sample tickets."""
    monkeypatch.setenv("ISSUEFLOW_DB", str(tmp_path / "test.db"))

    from app.main import create_app

    with TestClient(create_app()) as test_client:
        yield test_client
