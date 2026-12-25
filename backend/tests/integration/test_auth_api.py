import uuid

REGISTER_PAYLOAD = {
    "email": "  Ada.Lovelace@Example.COM ",
    "full_name": "  Ada Lovelace ",
    "password": "supersecret1",
}


def register(client, **overrides):
    payload = {**REGISTER_PAYLOAD, **overrides}
    return client.post("/auth/register", json=payload)


def login(client, email, password):
    return client.post("/auth/login", json={"email": email, "password": password})


def test_health_returns_ok(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_register_success(client):
    response = register(client)
    assert response.status_code == 201
    data = response.json()
    uuid.UUID(data["id"])
    assert data["email"] == "ada.lovelace@example.com"
    assert data["full_name"] == "Ada Lovelace"


def test_register_duplicate_email_conflicts(client):
    register(client)
    response = register(client)
    assert response.status_code == 409
    assert response.json()["detail"] == "Email is already registered"


def test_register_short_password_unprocessable(client):
    response = register(client, password="short")
    assert response.status_code == 422


def test_login_success_returns_bearer_token(client):
    register(client)
    response = login(client, "ada.lovelace@example.com", "supersecret1")
    assert response.status_code == 200
    data = response.json()
    assert data["token_type"] == "bearer"
    assert isinstance(data["access_token"], str)
    assert data["access_token"]


def test_login_wrong_password_unauthorized(client):
    register(client)
    response = login(client, "ada.lovelace@example.com", "wrong-password")
    assert response.status_code == 401


def test_login_unknown_email_unauthorized(client):
    response = login(client, "nobody@example.com", "supersecret1")
    assert response.status_code == 401


def test_me_with_valid_token(client):
    register(client)
    token = login(client, "ada.lovelace@example.com", "supersecret1").json()[
        "access_token"
    ]
    response = client.get(
        "/auth/me", headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["email"] == "ada.lovelace@example.com"
    assert data["full_name"] == "Ada Lovelace"


def test_me_missing_token_unauthorized(client):
    response = client.get("/auth/me")
    assert response.status_code == 401


def test_me_invalid_token_unauthorized(client):
    response = client.get(
        "/auth/me", headers={"Authorization": "Bearer not-a-real-token"}
    )
    assert response.status_code == 401
