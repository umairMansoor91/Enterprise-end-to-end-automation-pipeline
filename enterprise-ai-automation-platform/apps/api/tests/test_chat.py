from fastapi.testclient import TestClient
from app.main import app


def test_chat_route_requires_auth() -> None:
    client = TestClient(app)
    response = client.post('/api/v1/chat', json={"message": "hello"})
    assert response.status_code == 401


def test_chat_routing_with_auth() -> None:
    client = TestClient(app)
    response = client.post(
        '/api/v1/chat',
        headers={"x-api-key": "dev-key"},
        json={"message": "Can I schedule a demo?"},
    )
    assert response.status_code == 200
    assert response.json()["routed_agent"] == "scheduling"
