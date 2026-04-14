import uuid
import httpx
from datetime import date

BASE = "http://localhost:8000"

def create_user_and_get_token():
    email = f"ttrans+{uuid.uuid4().hex[:8]}@example.com"
    signup_payload = {"email": email, "name": "Trans Test", "password": "strongpass123"}
    r = httpx.post(f"{BASE}/api/auth/signup", json=signup_payload, timeout=10.0)
    assert r.status_code in (200,201)
    creds = {"email": email, "password": "strongpass123"}
    r = httpx.post(f"{BASE}/api/auth/login", json=creds, timeout=10.0)
    assert r.status_code == 200
    return r.json()["access_token"]

def test_create_and_list_transaction():
    token = create_user_and_get_token()
    headers = {"Authorization": f"Bearer {token}"}
    payload = {
        "title": "Teste pytest",
        "type": "expense",
        "amount": 42.5,
        "date": str(date.today())
    }
    r = httpx.post(f"{BASE}/api/transactions/", json=payload, headers=headers, timeout=10.0)
    assert r.status_code == 201
    tx = r.json()
    assert tx["title"] == payload["title"]
    assert float(tx["amount"]) == float(payload["amount"])

    # listar e confirmar que a transação aparece
    r = httpx.get(f"{BASE}/api/transactions/", headers=headers, timeout=10.0)
    assert r.status_code == 200

    js = r.json()
    # aceitar ambos os formatos: lista direta ou {"value": [...], ...}
    if isinstance(js, list):
        arr = js
    elif isinstance(js, dict) and "value" in js:
        arr = js.get("value", [])
    else:
        # fallback: se dict sem "value", tentar usar o próprio dict como lista de itens
        arr = js if isinstance(js, list) else []

    assert isinstance(arr, list)
    assert any(t.get("id") == tx.get("id") for t in arr)
