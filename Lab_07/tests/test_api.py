from fastapi.testclient import TestClient
from api.main import app


def test_homepage_and_assets():
    with TestClient(app) as client:
        home = client.get("/")
        assert home.status_code == 200
        assert "Get a guided price estimate" in home.text
        assert client.get("/styles.css").status_code == 200
        assert client.get("/app.js").status_code == 200


def test_api_routes():
    with TestClient(app) as client:
        assert client.get("/health").status_code == 200
        options = client.get("/options")
        assert options.status_code == 200
        assert "Brand" in options.json()
        response = client.post("/predict", json={
            "brand": "Toyota", "model": "Corolla GLI", "fuel": "Petrol",
            "year": 2016, "km": 60000
        })
        assert response.status_code == 200
        assert response.json()["estimate"] >= 0


def test_invalid_input_is_rejected():
    with TestClient(app) as client:
        response = client.post("/predict", json={
            "brand": "", "model": "Civic", "fuel": "Petrol",
            "year": 2016, "km": -10
        })
        assert response.status_code == 422
