from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_generate_plan():
    response = client.post("/plan", json={"command": "test", "user_id": "123"})
    assert response.status_code == 200
