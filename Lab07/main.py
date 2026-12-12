"""Single FastAPI entrypoint for Vercel and local development."""
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, ConfigDict, Field

import service

ROOT = Path(__file__).resolve().parent
UI_DIR = ROOT / "ui"

class CarDetails(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    brand: str = Field(min_length=1, max_length=60)
    model: str = Field(min_length=1, max_length=100)
    fuel: str = Field(min_length=1, max_length=30)
    year: int = Field(ge=1980, le=2026)
    km: float = Field(ge=0, le=1_000_000)

app = FastAPI(
    title="Pakistan Used Car Price Estimator",
    version="1.0.0",
    description="Educational used-car price estimate API using a saved Linear Regression model.",
)

@app.get("/", include_in_schema=False)
def homepage():
    return FileResponse(UI_DIR / "index.html")

@app.get("/styles.css", include_in_schema=False)
def styles():
    return FileResponse(UI_DIR / "styles.css", media_type="text/css")

@app.get("/app.js", include_in_schema=False)
def javascript():
    return FileResponse(UI_DIR / "app.js", media_type="application/javascript")

@app.get("/api", include_in_schema=False)
def api_home():
    return {"message": "Used Car Price Estimator API", "docs": "/docs", "health": "/health"}

@app.get("/health")
def health():
    try:
        service.load_resources()
        return {"status": "healthy", "model_loaded": True}
    except Exception as exc:
        raise HTTPException(status_code=503, detail=f"Model is not ready: {exc}")

@app.get("/api/health", include_in_schema=False)
def api_health():
    return health()

@app.get("/options")
def options():
    try:
        return service.get_options()
    except Exception as exc:
        raise HTTPException(status_code=503, detail=f"Car options unavailable: {exc}")

@app.post("/predict")
def predict(details: CarDetails):
    try:
        return service.predict(details)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc))
    except Exception:
        raise HTTPException(status_code=500, detail="Prediction could not be completed. Please try again.")
