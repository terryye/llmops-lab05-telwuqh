from fastapi.testclient import TestClient

from src.api import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_predict_endpoint(monkeypatch):
    monkeypatch.setattr(
        "src.api.generate_response",
        lambda text: {"response": "answer", "model": "test-model"},
    )

    response = client.post("/predict", json={"text": "A service issue"})

    assert response.status_code == 200
    assert response.json() == {"response": "answer", "model": "test-model"}


def test_predict_rejects_missing_or_empty_text():
    assert client.post("/predict", json={}).status_code == 422
    assert client.post("/predict", json={"text": ""}).status_code == 422


def test_metrics_endpoint(monkeypatch):
    monkeypatch.setattr(
        "src.api.get_metrics", lambda: {"request_count": 2, "average_latency": 0.1}
    )

    response = client.get("/metrics")

    assert response.status_code == 200
    assert response.json()["request_count"] == 2
