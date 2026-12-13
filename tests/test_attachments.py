def test_download_attachment(client):
    response = client.get("/tickets/18/attachment", params={"file": "ticket-18-upload-error.txt"})

    assert response.status_code == 200
    assert "Upload rejected" in response.text


def test_attachment_of_unknown_ticket(client):
    response = client.get("/tickets/999/attachment", params={"file": "ticket-18-upload-error.txt"})

    assert response.status_code == 404
