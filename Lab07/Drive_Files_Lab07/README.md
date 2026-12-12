# Drive Files AI — Lab 07
**From trained model to a guided used-car estimate**

This project follows the Lab 07 handout: save a fitted scikit-learn pipeline with `joblib`, serve it through FastAPI, validate requests with Pydantic, and connect a responsive HTML/CSS/JavaScript interface.

## Included
- `backend/app/model.joblib` — trained preprocessing + Linear Regression pipeline
- `backend/app/main.py` — FastAPI app and `/`, `/options`, `/health`, `/predict` routes
- `backend/app/schemas.py` — request validation
- `backend/app/service.py` — model loading and prediction service
- `backend/app/metadata.json`, `input_schema.json`, `metrics.json`
- `backend/tests/test_api.py` — API smoke tests
- `frontend/` — responsive web interface and generated realistic car hero image
- `data_pakistan_used_cars_clean.csv` — source dataset used for training

## Run on Windows
1. Install Python 3.10 or newer.
2. Extract the ZIP.
3. Open the extracted `Drive Files_Lab07` folder in VS Code.
4. Open Terminal and run:

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python run.py
```

5. Open **http://127.0.0.1:8000** in your browser.
6. API documentation: **http://127.0.0.1:8000/docs**
7. Health check: **http://127.0.0.1:8000/health**

## Run tests
With the virtual environment active, from the `backend` folder:

```bash
pip install pytest
python -m pytest -q
```

## Model/data notes
Training follows the Lab 06 Task 4–6 filtering and feature design:
- Six models: Mehran VXR, Alto, Cultus VXR, City IVTEC, Civic (renamed from Civic VTi Oriel Prosmatec), Corolla GLI
- Cash listings; years 2005–2018; Petrol/CNG; price 1–40 lakh; mileage 1,000–300,000 km
- Features: `Age`, `KM_k`, `CNG`, `Model`; target: `Price_lakh`
- `Age = 2020 - Year`, matching the historical `Age` column in the supplied dataset.
- Train/test split: 80/20, `random_state=42`

Holdout metrics:
- MAE: **1.243 lakh**
- RMSE: **1.831 lakh**
- R²: **0.8972**

## Important
The supplied dataset contains historical classified listings. Estimates are educational and indicative, not current market valuations. Condition, city, variant, accident history, documentation and current demand are not included in this model. Only the six supported models and Petrol/CNG are accepted.

## Troubleshooting
- If `pip` is not recognized, use `python -m pip install -r requirements.txt`.
- If port 8000 is busy, change port `8000` in `backend/run.py` and open that same port in the browser.
- Keep `model.joblib`, `metadata.json`, `metrics.json`, and `input_schema.json` together in `backend/app`.
- Do not open `index.html` by double-clicking it; run FastAPI and visit the local URL so the UI and API share one origin.
