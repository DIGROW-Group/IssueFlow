def test_frontend_can_call_the_api(client):
    response = client.options(
        "/tickets",
        headers={"Origin": "http://localhost:5173", "Access-Control-Request-Method": "GET"},
    )

    assert response.status_code == 200
    assert "access-control-allow-origin" in response.headers
