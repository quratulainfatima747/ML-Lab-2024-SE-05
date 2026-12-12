from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from api.schemas import PredictRequest, PredictResponse
from api.service import get_options, predict_price, model_status

BASE = Path(__file__).resolve().parent
app = FastAPI(title="Pakistan Used Car Price Estimator", version="1.0.0")
app.mount("/static", StaticFiles(directory=BASE / "ui"), name="static")

@app.get("/", include_in_schema=False)
def home():
    return FileResponse(BASE / "ui" / "index.html")

@app.get("/health")
def health():
    return {"status":"ok", "model_loaded": model_status(), "message":"API is ready"}

@app.get("/options")
def options():
    return get_options()

@app.post("/predict", response_model=PredictResponse)
def predict(payload: PredictRequest):
    try:
        return predict_price(payload)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc))
    except Exception:
        raise HTTPException(status_code=500, detail="Prediction service failed. Check deployment logs.")
