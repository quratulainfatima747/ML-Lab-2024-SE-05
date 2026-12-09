from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["model_loaded"] is True

def test_options():
    response = client.get("/options")
    assert response.status_code == 200
    assert "Corolla GLI" in response.json()["models"]

def test_predict():
    response = client.post("/predict", json={"model":"Corolla GLI","year":2014,"km":85000,"fuel":"Petrol"})
    assert response.status_code == 200
    assert response.json()["estimate_lakh"] >= 0

def test_invalid_year():
    response = client.post("/predict", json={"model":"Corolla GLI","year":2024,"km":85000,"fuel":"Petrol"})
    assert response.status_code == 422
