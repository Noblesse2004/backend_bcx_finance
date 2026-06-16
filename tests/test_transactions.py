import uuid
import pytest


async def setup(client):
    await client.post("/api/v1/auth/register", json={
        "nom": "Test", "telephone": "+22670000003", "password": "Pass123!"
    })
    r = await client.post("/api/v1/auth/login", json={"telephone": "+22670000003", "password": "Pass123!"})
    token = r.json()["data"]["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    b = await client.post("/api/v1/businesses", json={"nom": "Ma Boutique"}, headers=headers)
    business_id = b.json()["data"]["id"]
    cat = await client.post("/api/v1/categories", json={"code": "70", "nom": "Ventes", "type": "income"}, headers=headers)
    category_id = cat.json()["data"]["id"]
    return headers, business_id, category_id


@pytest.mark.asyncio
async def test_create_transaction(client):
    headers, business_id, category_id = await setup(client)
    client_tx_id = str(uuid.uuid4())
    response = await client.post(
        f"/api/v1/businesses/{business_id}/transactions",
        json={
            "client_transaction_id": client_tx_id,
            "category_id": category_id,
            "type": "income",
            "amount": "50000.00",
            "transaction_date": "2025-01-15",
        },
        headers=headers,
    )
    assert response.status_code == 200
    assert response.json()["data"]["amount"] == "50000.00"


@pytest.mark.asyncio
async def test_idempotent_transaction(client):
    headers, business_id, category_id = await setup(client)
    client_tx_id = str(uuid.uuid4())
    payload = {
        "client_transaction_id": client_tx_id,
        "category_id": category_id,
        "type": "income",
        "amount": "10000.00",
        "transaction_date": "2025-01-15",
    }
    r1 = await client.post(f"/api/v1/businesses/{business_id}/transactions", json=payload, headers=headers)
    r2 = await client.post(f"/api/v1/businesses/{business_id}/transactions", json=payload, headers=headers)
    assert r1.json()["data"]["id"] == r2.json()["data"]["id"]


@pytest.mark.asyncio
async def test_balance(client):
    headers, business_id, category_id = await setup(client)
    await client.post(f"/api/v1/businesses/{business_id}/transactions", json={
        "client_transaction_id": str(uuid.uuid4()), "category_id": category_id,
        "type": "income", "amount": "100000.00", "transaction_date": "2025-01-10",
    }, headers=headers)
    await client.post(f"/api/v1/businesses/{business_id}/transactions", json={
        "client_transaction_id": str(uuid.uuid4()), "category_id": category_id,
        "type": "expense", "amount": "30000.00", "transaction_date": "2025-01-12",
    }, headers=headers)
    r = await client.get(f"/api/v1/businesses/{business_id}/transactions/balance", headers=headers)
    assert r.status_code == 200
    data = r.json()["data"]
    assert float(data["solde"]) == 70000.0
