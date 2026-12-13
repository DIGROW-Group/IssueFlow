def test_sort_by_creation_date_descending(client):
    params = {"sort": "created_at", "order": "desc", "page_size": 5}
    items = client.get("/tickets", params=params).json()["items"]
    dates = [ticket["created_at"] for ticket in items]

    assert dates == sorted(dates, reverse=True)


def test_default_order_is_by_id(client):
    ids = [ticket["id"] for ticket in client.get("/tickets").json()["items"]]

    assert ids == sorted(ids)
