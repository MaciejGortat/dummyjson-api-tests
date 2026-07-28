def test_get_current_user_profile(api_client, base_url, auth_headers):
    """Verify that requesting the current user profile with valid authentication headers returns 200 OK and the expected username."""
    response = api_client.get(f"{base_url}/auth/me", headers=auth_headers)
    assert response.status_code == 200
    payload = response.json()
    assert payload["username"] == "emilys"


def test_login_invalid_password(api_client, base_url):
    """Verify that logging in with an invalid password returns 400 Bad Request with an error message and omits authentication tokens."""
    payload = {"username": "emilys", "password": "wrong_password_123"}
    response = api_client.post(f"{base_url}/auth/login", json=payload)
    assert response.status_code == 400
    data = response.json()
    assert data.get("message") == "Invalid credentials"
    assert "token" not in data
    assert "accessToken" not in data