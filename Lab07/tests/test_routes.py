from fastapi.testclient import TestClient
from main import app as application

def test_frontend_and_assets():
    with TestClient(application) as client:
        assert client.get("/").status_code == 200
        assert client.get("/styles.css").status_code == 200
        assert client.get("/app.js").status_code == 200

def test_health_options_and_prediction():
    with TestClient(application) as client:
        assert client.get("/health").json()["model_loaded"] is True
        available = client.get("/options")
        assert available.status_code == 200
        assert available.json()["Brand"]
        response = client.post("/predict", json={
            "brand": "Toyota", "model": "Corolla GLI", "fuel": "Petrol",
            "year": 2016, "km": 60000,
        })
        assert response.status_code == 200
        assert response.json()["estimate"] >= 0

def test_invalid_request_rejected():
    with TestClient(application) as client:
        response = client.post("/predict", json={
            "brand": "", "model": "Civic", "fuel": "Petrol",
            "year": 2016, "km": -10,
        })
        assert response.status_code == 422
