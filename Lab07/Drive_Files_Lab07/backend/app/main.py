from pathlib import Path
import json
import logging
import math
import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from .schemas import CarRequest
from .service import ModelService

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s %(message)s")
logger = logging.getLogger("drivefiles")
BASE_DIR = Path(__file__).resolve().parents[2]
APP_DIR = Path(__file__).resolve().parent
FRONTEND_DIR = BASE_DIR / "frontend"

app = FastAPI(title="Drive Files AI", description="Used-car price estimate API trained on the Lab 06 Pakistan used-cars dataset.", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=False, allow_methods=["GET", "POST"], allow_headers=["*"])
app.mount("/assets", StaticFiles(directory=FRONTEND_DIR / "assets"), name="assets")
service = ModelService(APP_DIR / "model.joblib", APP_DIR / "metadata.json", APP_DIR / "metrics.json")

@app.get("/", include_in_schema=False)
def home():
    return FileResponse(FRONTEND_DIR / "index.html")

@app.get("/options")
def options():
    return service.options()

@app.get("/health")
def health():
    return {"status": "ok" if service.ready else "degraded", "model_loaded": service.ready, "model": service.metadata.get("project", "Drive Files AI")}

@app.post("/predict")
def predict(payload: CarRequest):
    try:
        return service.predict(payload)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except Exception:
        logger.exception("Prediction failed")
        raise HTTPException(status_code=500, detail="Prediction could not be completed. Please try again or contact the project team.")
