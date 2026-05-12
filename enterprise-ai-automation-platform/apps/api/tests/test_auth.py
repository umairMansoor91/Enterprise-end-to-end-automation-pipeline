from fastapi.testclient import TestClient
from app.main import app


def test_auth_required() -> None:
    client = TestClient(app)
    response = client.get('/api/v1/leads')
    assert response.status_code == 401
