from fastapi.testclient import TestClient
from main import app
from self_improvement.code_review import CodeReviewAgent
from self_improvement.refactor import AutoRefactor
from self_improvement.analyzer import PerformanceAnalyzer

client = TestClient(app)

def test_self_improve_endpoint():
    response = client.post("/improve", json={"code": "def foo(): pass"})
    assert response.status_code == 200
    assert "review" in response.json()
    assert "improved_code" in response.json()

def test_code_review_agent():
    agent = CodeReviewAgent()
    result = agent.review("def foo(): pass")
    assert result["status"] == "passed"

def test_auto_refactor():
    refactorer = AutoRefactor()
    code = "def foo(): pass"
    result = refactorer.refactor(code)
    assert result == code

def test_performance_analyzer():
    analyzer = PerformanceAnalyzer()
    result = analyzer.analyze({"time": 10})
    assert "efficiency_score" in result
