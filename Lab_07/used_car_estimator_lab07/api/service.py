from pathlib import Path
import json
import joblib
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = ROOT / "saved_model"
MODEL_PATH = MODEL_DIR / "model.joblib"

_model = None
_options = None

def load_resources():
    global _model, _options
    if not MODEL_PATH.exists():
        raise RuntimeError(
            "Saved model is missing. Run `python train_model.py` from the project folder first."
        )
    _model = joblib.load(MODEL_PATH)
    options_path = MODEL_DIR / "options.json"
    _options = json.loads(options_path.read_text(encoding="utf-8")) if options_path.exists() else {}
    return _model

def get_options():
    if _options is None:
        load_resources()
    return _options

def predict(details):
    if _model is None:
        load_resources()
    row = pd.DataFrame([{
        "Brand": details.brand,
        "Model": details.model,
        "Fuel": details.fuel,
        "Year": details.year,
        "KMs Driven": details.km,
    }])
    value = float(_model.predict(row)[0])
    value = max(0.0, value)
    warning = (
        "Estimate only. Actual market prices vary with condition, location, documents, "
        "variant and negotiation. Use this as a rough guide, not a guaranteed selling price."
    )
    return {"estimate": round(value, 2), "currency": "PKR", "unit": "lakh", "warning": warning}
