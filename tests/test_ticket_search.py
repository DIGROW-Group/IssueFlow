def titles(body):
    return [ticket["title"] for ticket in body["items"]]


def test_search_is_case_insensitive_and_partial(client):
    body = client.get("/tickets", params={"q": "LOGIN"}).json()

    assert titles(body) == [
        "Login fails on Safari",
        "[Imported] Login page not accessible with screen readers",
    ]
    assert body["total"] == 2


def test_empty_search_returns_normal_listing(client):
    assert client.get("/tickets", params={"q": ""}).json() == client.get("/tickets").json()


def test_search_keeps_closed_tickets_hidden_by_default(client):
    assert client.get("/tickets", params={"q": "session"}).json()["total"] == 0

    closed = client.get("/tickets", params={"q": "session", "status": "closed"}).json()
    assert titles(closed) == ["Session expires during checkout"]


def test_search_preserves_pagination(client):
    body = client.get("/tickets", params={"q": "imported", "page_size": 2, "page": 2}).json()

    assert body["total"] == 4
    assert len(body["items"]) == 2


def test_search_without_match_returns_empty_list(client):
    body = client.get("/tickets", params={"q": "no such ticket"}).json()

    assert body["items"] == []
    assert body["total"] == 0


def test_search_treats_wildcards_as_text(client):
    assert client.get("/tickets", params={"q": "%"}).json()["total"] == 0
    assert client.get("/tickets", params={"q": "_"}).json()["total"] == 0
