import pytest


async def get_token(client) -> str:
    await client.post("/api/v1/auth/register", json={
        "nom": "Test User", "telephone": "+22670000002", "password": "Pass123!"
    })
    r = await client.post("/api/v1/auth/login", json={"telephone": "+22670000002", "password": "Pass123!"})
    return r.json()["data"]["access_token"]


@pytest.mark.asyncio
async def test_create_business(client):
    token = await get_token(client)
    response = await client.post(
        "/api/v1/businesses",
        json={"nom": "Boutique Fatou", "secteur": "Commerce", "ville": "Ouagadougou"},
        headers={"Authorization": f"Bearer {token}"},
    )
    assert response.status_code == 200
    assert response.json()["data"]["nom"] == "Boutique Fatou"


@pytest.mark.asyncio
async def test_list_businesses(client):
    token = await get_token(client)
    await client.post("/api/v1/businesses", json={"nom": "Shop 1"}, headers={"Authorization": f"Bearer {token}"})
    await client.post("/api/v1/businesses", json={"nom": "Shop 2"}, headers={"Authorization": f"Bearer {token}"})
    response = await client.get("/api/v1/businesses", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert len(response.json()["data"]) == 2
