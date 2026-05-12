from fastapi.testclient import TestClient
from app.main import app


def test_create_lead_requires_auth() -> None:
    client = TestClient(app)
    response = client.post('/api/v1/leads', json={"organization_id": 1, "email": "a@b.com"})
    assert response.status_code == 401


def test_create_workflow_requires_auth() -> None:
    client = TestClient(app)
    response = client.post(
        '/api/v1/workflows',
        json={"organization_id": 1, "name": "Lead Followup", "trigger": "lead.qualified", "definition": {}},
    )
    assert response.status_code == 401
