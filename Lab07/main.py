from pathlib import Path
import json
import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field, field_validator

ROOT = Path(__file__).resolve().parent
MODEL_PATH = ROOT / "model.joblib"
SCHEMA = json.loads((ROOT / "input_schema.json").read_text(encoding="utf-8"))
model = joblib.load(MODEL_PATH)

app = FastAPI(title="Pakistan Used Car Price Estimator",
              description="Used-car estimate based on the supplied Pakistan used-car dataset.",
              version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"],
                   allow_headers=["*"])
app.mount("/ui", StaticFiles(directory=ROOT / "ui"), name="ui")

class CarRequest(BaseModel):
    model: str = Field(..., description="Supported car model")
    year: int = Field(..., ge=2005, le=2018)
    km: int = Field(..., ge=1000, le=300000)
    fuel: str

    @field_validator("model")
    @classmethod
    def valid_model(cls, value):
        if value not in SCHEMA["models"]:
            raise ValueError("Choose a model listed by GET /options.")
        return value

    @field_validator("fuel")
    @classmethod
    def valid_fuel(cls, value):
        if value not in SCHEMA["fuels"]:
            raise ValueError("Fuel must be Petrol or CNG.")
        return value

@app.get("/", include_in_schema=False)
def home():
    return FileResponse(ROOT / "ui" / "index.html")

@app.get("/options")
def options():
    return SCHEMA

@app.get("/health")
def health():
    return {"status": "ready", "model_loaded": MODEL_PATH.exists()}

@app.post("/predict")
def predict(car: CarRequest):
    # The supplied Lab 06 dataset defines Age relative to 2020.
    row = pd.DataFrame([{
        "Age": 2020 - car.year,
        "KM_k": car.km / 1000.0,
        "CNG": 1 if car.fuel == "CNG" else 0,
        "Model": car.model
    }])
    try:
        estimate = float(model.predict(row)[0])
    except Exception as exc:
        raise HTTPException(status_code=500, detail="Prediction could not be completed.") from exc
    warning = ("This is an estimate, not a guaranteed market price. Actual value depends on "
               "condition, maintenance, accident history, location and market changes.")
    return {"estimate_lakh": round(max(0.0, estimate), 2),
            "currency": "PKR", "unit": "lakh", "warning": warning}
