from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_execute_action_mock():
    response = client.post("/execute", json={"action": "unknown", "params": {}})
    assert response.status_code == 200
