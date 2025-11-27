import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture(scope="module")
def client():
    with TestClient(app) as test_client:
        yield test_client


def test_health_check(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_predict_happy_path(client):
    payload = {
        "age": 30,
        "income": 60000.0,
        "months_on_book": 12,
        "credit_limit": 15000.0,
    }
    response = client.post("/predict", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "prediction" in data
    assert data["prediction"] in ["low_risk", "high_risk"]
    assert "score" in data
    assert isinstance(data["score"], float)
    assert "model_version" in data


def test_predict_bad_input_422(client):
    payload = {
        "age": 30,
        "months_on_book": 12,
        "credit_limit": 15000.0,
    }
    response = client.post("/predict", json=payload)
    assert response.status_code == 422


def test_predict_income_zero_internal_error(client):
    payload = {
        "age": 30,
        "income": 0.0,
        "months_on_book": 12,
        "credit_limit": 15000.0,
    }
    response = client.post("/predict", json=payload)
    assert response.status_code == 500
    body = response.json()
    assert body["detail"].startswith("Internal model error:")
