import uuid
import httpx

BASE = "http://localhost:8000"

def test_signup_and_login():
    # email único para evitar colisões
    email = f"test+{uuid.uuid4().hex[:8]}@example.com"
    signup_payload = {"email": email, "name": "Test User", "password": "testpassword123"}

    r = httpx.post(f"{BASE}/api/auth/signup", json=signup_payload, timeout=10.0)
    assert r.status_code == 200 or r.status_code == 201

    creds = {"email": email, "password": "testpassword123"}
    r = httpx.post(f"{BASE}/api/auth/login", json=creds, timeout=10.0)
    assert r.status_code == 200
    data = r.json()
    assert "access_token" in data
    assert data.get("token_type", "").lower() == "bearer"
