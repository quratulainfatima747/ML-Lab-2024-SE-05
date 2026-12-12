from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from api.schemas import CarDetails
from api import service

ROOT = Path(__file__).resolve().parents[1]
UI_DIR = ROOT / "ui"


@asynccontextmanager
async def lifespan(app: FastAPI):
    service.load_resources()
    yield


app = FastAPI(
    title="Pakistan Used Car Price Estimator API",
    version="1.0.1",
    description="A simple API that serves a saved Linear Regression model.",
    lifespan=lifespan,
)


@app.get("/", include_in_schema=False)
def home():
    return FileResponse(UI_DIR / "index.html")


@app.get("/styles.css", include_in_schema=False)
def styles():
    return FileResponse(UI_DIR / "styles.css", media_type="text/css")


@app.get("/app.js", include_in_schema=False)
def javascript():
    return FileResponse(UI_DIR / "app.js", media_type="application/javascript")


@app.get("/api", include_in_schema=False)
def api_home():
    return {"message": "Used Car Price Estimator API", "docs": "/docs"}


@app.get("/health")
def health():
    try:
        service.get_options()
        return {"status": "ready", "model_loaded": True}
    except Exception as exc:
        raise HTTPException(status_code=503, detail=str(exc))


@app.get("/api/health", include_in_schema=False)
def api_health():
    return health()


@app.get("/options")
def options():
    try:
        return service.get_options()
    except Exception as exc:
        raise HTTPException(status_code=503, detail="Car choices are temporarily unavailable.")


@app.post("/predict")
def predict(details: CarDetails):
    try:
        return service.predict(details)
    except Exception:
        raise HTTPException(status_code=500, detail="Prediction could not be completed. Please try again.")
