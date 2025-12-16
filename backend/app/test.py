from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

# -----------------------------
# 1. LOGIN TEST
# -----------------------------
def test_login():
    response = client.post(
        "/login",
        json={
            "username": "ba_user",
            "password": "ba_password123"
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"

    return data["access_token"]


# -----------------------------
# 2. GET EVENTS (AUTHORIZED)
# -----------------------------
def test_get_events():
    token = test_login()

    response = client.get(
        "/events",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)


# -----------------------------
# 3. CREATE EVENT (AUTHORIZED)
# -----------------------------
def test_create_event():
    token = test_login()

    response = client.post(
        "/events",
        headers={
            "Authorization": f"Bearer {token}"
        },
        json={
            "title": "Test Event",
            "description": "Created from test.py"
        }
    )

    assert response.status_code == 200
    data = response.json()

    # Validate auto-generated fields
    assert "eventId" in data
    assert "eventDate" in data
    assert "startTime" in data
    assert "endTime" in data
    assert "createdBy" in data
