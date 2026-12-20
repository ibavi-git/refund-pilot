from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_root_returns_welcome_message_and_running_status():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to RefundPilot",
        "status": "running",
    }


def test_health_returns_healthy_status():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}
