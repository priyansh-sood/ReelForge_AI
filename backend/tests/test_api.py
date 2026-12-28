from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_create_project():
    response = client.post(
        "/api/v1/projects",
        json={
            "prompt": "Explain how neural networks learn",
            "duration_seconds": 40,
        },
    )
    assert response.status_code == 201
    data = response.json()
    assert data["duration_seconds"] == 40
    assert data["status"] == "draft"
