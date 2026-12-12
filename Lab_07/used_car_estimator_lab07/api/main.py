from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from api.schemas import CarDetails
from api import service

@asynccontextmanager
async def lifespan(app: FastAPI):
    service.load_resources()
    yield

app = FastAPI(
    title="Pakistan Used Car Price Estimator API",
    version="1.0.0",
    description="A simple API that serves a saved Linear Regression model.",
    lifespan=lifespan,
)

@app.get("/")
def root():
    return {"message": "Used Car Price Estimator API", "docs": "/docs"}

@app.get("/health")
def health():
    try:
        service.get_options()
        return {"status": "ready", "model_loaded": True}
    except Exception as exc:
        raise HTTPException(status_code=503, detail=str(exc))

@app.get("/options")
def options():
    try:
        return service.get_options()
    except Exception as exc:
        raise HTTPException(status_code=503, detail=str(exc))

@app.post("/predict")
def predict(details: CarDetails):
    try:
        return service.predict(details)
    except Exception as exc:
        raise HTTPException(status_code=500, detail="Prediction could not be completed.")
