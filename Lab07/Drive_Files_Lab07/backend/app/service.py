import json
from pathlib import Path
import joblib
import pandas as pd

class ModelService:
    def __init__(self, model_path: Path, metadata_path: Path, metrics_path: Path):
        self.ready = False
        self.model = None
        self.metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
        self.metrics = json.loads(metrics_path.read_text(encoding="utf-8"))
        if not model_path.exists():
            raise FileNotFoundError(f"Trained model not found: {model_path}")
        self.model = joblib.load(model_path)
        self.ready = True

    def options(self):
        return {
            "models": self.metadata["models"],
            "fuel_choices": self.metadata["fuel_choices"],
            "year_min": 2005,
            "year_max": 2018,
            "km_min": 1000,
            "km_max": 300000,
            "currency": "PKR",
            "unit": "lakh",
            "metrics": self.metrics
        }

    def predict(self, payload):
        data = payload.model_dump() if hasattr(payload, "model_dump") else payload.dict()
        if data["model"] not in self.metadata["models"]:
            raise ValueError("Please select one of the supported car models.")
        if data["fuel"] not in self.metadata["fuel_choices"]:
            raise ValueError("Please select Petrol or CNG.")
        age = 2020 - int(data["year"])
        km_k = float(data["km"]) / 1000.0
        cng = 1 if data["fuel"] == "CNG" else 0
        frame = pd.DataFrame([{"Age": age, "KM_k": km_k, "CNG": cng, "Model": data["model"]}])
        estimate = float(self.model.predict(frame)[0])
        # Do not present impossible negative outputs as a meaningful price.
        estimate = max(0.0, estimate)
        return {
            "estimate_lakh": round(estimate, 2),
            "estimate_pkr": int(round(estimate * 100000)),
            "currency": "PKR",
            "unit": "lakh",
            "input": data,
            "warning": "Indicative estimate based on historical classified listings and a limited feature set. Actual value depends on condition, variant, city, documentation and current market conditions."
        }
