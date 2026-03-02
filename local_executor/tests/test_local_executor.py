from fastapi.testclient import TestClient
from main import app
import pytest

client = TestClient(app)

def test_execute_action_mock():
    # Test an action that exists in the mock logic
    response = client.post("/execute", json={"action": "navigate", "params": {"url": "https://example.com"}})
    assert response.status_code == 200
    assert response.json()["status"] == "success"
