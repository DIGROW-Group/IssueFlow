def test_filter_by_assignee(client):
    body = client.get("/tickets", params={"assignee": "karim"}).json()

    assert body["total"] == 3
    assert {ticket["assignee"] for ticket in body["items"]} == {"karim"}
