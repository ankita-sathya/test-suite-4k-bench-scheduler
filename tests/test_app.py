import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from app import app

def test_health():
    client = app.test_client()
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"

def test_scenarios_are_200():
    client = app.test_client()
    response = client.get("/api/scenarios")
    assert response.status_code == 200
    assert response.get_json()["count"] == 200

def test_analyze():
    client = app.test_client()
    response = client.post("/api/analyze", json={"rows": [{"expected_outcome": "PASS", "confidence": 0.95, "latency_ms": 42}]})
    assert response.status_code == 200
    assert response.get_json()["pass_rate"] == 100.0

def test_index():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"200-Scenario Explorer" in response.data
