import pytest

REGISTER_PAYLOAD = {
    "nom": "Fatou Diallo",
    "telephone": "+22670000001",
    "password": "SecurePass123!",
}


@pytest.mark.asyncio
async def test_register(client):
    response = await client.post("/api/v1/auth/register", json=REGISTER_PAYLOAD)
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "access_token" in data["data"]


@pytest.mark.asyncio
async def test_register_duplicate_telephone(client):
    await client.post("/api/v1/auth/register", json=REGISTER_PAYLOAD)
    response = await client.post("/api/v1/auth/register", json=REGISTER_PAYLOAD)
    assert response.status_code == 409


@pytest.mark.asyncio
async def test_login(client):
    await client.post("/api/v1/auth/register", json=REGISTER_PAYLOAD)
    response = await client.post("/api/v1/auth/login", json={
        "telephone": REGISTER_PAYLOAD["telephone"],
        "password": REGISTER_PAYLOAD["password"],
    })
    assert response.status_code == 200
    assert "access_token" in response.json()["data"]


@pytest.mark.asyncio
async def test_login_wrong_password(client):
    await client.post("/api/v1/auth/register", json=REGISTER_PAYLOAD)
    response = await client.post("/api/v1/auth/login", json={
        "telephone": REGISTER_PAYLOAD["telephone"],
        "password": "wrongpassword",
    })
    assert response.status_code == 401
