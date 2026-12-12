"""Load the saved estimator and serve prediction helpers."""
from pathlib import Path
import json
import joblib
import pandas as pd

ROOT = Path(__file__).resolve().parent
MODEL_PATH = ROOT / "saved_model" / "model.joblib"
OPTIONS_PATH = ROOT / "saved_model" / "options.json"
_model = None
_options = None

def load_resources():
    global _model, _options
    if _model is None:
        if not MODEL_PATH.is_file():
            raise FileNotFoundError(f"Required model file is missing: {MODEL_PATH}")
        if not OPTIONS_PATH.is_file():
            raise FileNotFoundError(f"Required options file is missing: {OPTIONS_PATH}")
        _model = joblib.load(MODEL_PATH)
        _options = json.loads(OPTIONS_PATH.read_text(encoding="utf-8"))
    return _model

def get_options():
    if _options is None:
        load_resources()
    return _options

def predict(details):
    model = load_resources()
    row = pd.DataFrame([{
        "Brand": details.brand,
        "Model": details.model,
        "Fuel": details.fuel,
        "Year": details.year,
        "KMs Driven": details.km,
    }])
    estimate = max(0.0, float(model.predict(row)[0]))
    return {
        "estimate": round(estimate, 2),
        "currency": "PKR",
        "unit": "lakh",
        "warning": (
            "This is an educational estimate, not a guaranteed market price. "
            "Actual value depends on condition, location, documents, variant and negotiation."
        ),
    }
