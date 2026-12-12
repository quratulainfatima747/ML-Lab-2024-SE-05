from fastapi.testclient import TestClient
from main import app
client=TestClient(app)
def test_health_and_model():
    r=client.get("/health")
    assert r.status_code==200
    assert r.json()["model_loaded"] is True
def test_options():
    r=client.get("/options")
    assert r.status_code==200 and "Civic" in r.json()["models"]
def test_prediction():
    r=client.post("/predict",json={"model":"Civic","year":2014,"km":85000,"fuel":"Petrol"})
    assert r.status_code==200
    assert r.json()["estimate_lakh"]>=0
def test_invalid_year():
    r=client.post("/predict",json={"model":"Civic","year":1999,"km":85000,"fuel":"Petrol"})
    assert r.status_code==422
