from fastapi.testclient import TestClient
from main import app
client=TestClient(app)
def test_health():
    r=client.get("/health"); assert r.status_code==200 and r.json()["model_loaded"]
def test_options():
    r=client.get("/options"); assert r.status_code==200 and "Civic" in r.json()["models"]
def test_prediction():
    r=client.post("/predict",json={"model":"Civic","year":2014,"km":85000,"fuel":"Petrol"})
    assert r.status_code==200 and r.json()["estimate_lakh"]>=0
