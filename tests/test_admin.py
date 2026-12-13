from app import settings


def test_purge_closed_tickets(client, monkeypatch):
    monkeypatch.setattr(settings, "ADMIN_TOKEN", "test-token")

    response = client.delete("/admin/closed-tickets", headers={"X-Admin-Token": "test-token"})

    assert response.status_code == 200
    assert response.json() == {"deleted": 6}
    assert client.get("/tickets", params={"status": "closed"}).json()["total"] == 0


def test_purge_rejects_a_wrong_token(client, monkeypatch):
    monkeypatch.setattr(settings, "ADMIN_TOKEN", "test-token")

    response = client.delete("/admin/closed-tickets", headers={"X-Admin-Token": "wrong"})

    assert response.status_code == 403
    assert response.json()["error"]["code"] == "forbidden"
