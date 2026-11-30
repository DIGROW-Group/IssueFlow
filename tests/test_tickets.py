def test_list_returns_first_page(client):
    response = client.get("/tickets")

    assert response.status_code == 200
    body = response.json()
    assert body["page"] == 1
    assert body["page_size"] == 10
    assert len(body["items"]) == 10


def test_list_paginates(client):
    first = client.get("/tickets", params={"page": 1, "page_size": 5}).json()
    second = client.get("/tickets", params={"page": 2, "page_size": 5}).json()

    first_ids = {ticket["id"] for ticket in first["items"]}
    second_ids = {ticket["id"] for ticket in second["items"]}
    assert len(first_ids) == 5
    assert not first_ids & second_ids


def test_list_filters_by_status(client):
    body = client.get("/tickets", params={"status": "in_progress"}).json()

    assert body["items"]
    assert all(ticket["status"] == "in_progress" for ticket in body["items"])


def test_list_rejects_unknown_status(client):
    response = client.get("/tickets", params={"status": "done"})

    assert response.status_code == 422
    assert response.json()["error"]["code"] == "invalid_status"


def test_get_ticket(client):
    response = client.get("/tickets/1")

    assert response.status_code == 200
    assert response.json()["title"] == "Login fails on Safari"
    assert response.json()["priority"] == "high"


def test_get_missing_ticket_returns_404(client):
    response = client.get("/tickets/9999")

    assert response.status_code == 404
    assert response.json() == {
        "error": {"code": "ticket_not_found", "message": "Ticket 9999 does not exist."}
    }


def test_create_ticket(client):
    response = client.post(
        "/tickets", json={"title": "Footer shows last year", "priority": "low"}
    )

    assert response.status_code == 201
    ticket = response.json()
    assert ticket["status"] == "open"
    assert ticket["priority"] == "low"
    assert client.get(f"/tickets/{ticket['id']}").status_code == 200
