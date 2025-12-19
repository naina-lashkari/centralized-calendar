from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_login():
    response = client.post(
        "/auth/login",
        json={
            "username": "test_user",
            "password": "test123"
        }
    )
    assert response.status_code == 200
    assert "access_token" in response.json()
