# Pakistan Used Car Price Estimator — Deployment Bundle

A deployable FastAPI + HTML/CSS/JavaScript application built from the uploaded Lab 07 slides, Lab 06 starter notebook and Pakistan used-cars CSV.

## Included
- `main.py`: FastAPI app with `GET /options`, `GET /health`, and `POST /predict`.
- `model.joblib`: trained scikit-learn preprocessing + Linear Regression pipeline.
- `ui/`: responsive browser interface.
- `input_schema.json`: accepted models, fuels and input limits.
- `metrics.json`: held-out test metrics.
- `pakistan_used_cars_clean.csv`: supplied dataset.
- `Lab06_Starter.ipynb` and `Lab07_making_a_model_useable.pptx`: original course materials.
- `requirements.txt`, `render.yaml`, `Dockerfile`: deployment configuration.

## Run locally (Windows)
1. Install Python 3.11 or newer.
2. Extract this ZIP and open Command Prompt in the extracted folder.
3. Run:
   ```bash
   py -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   uvicorn main:app --reload
   ```
4. Open `http://127.0.0.1:8000` in your browser.
5. API docs: `http://127.0.0.1:8000/docs`.

## Deploy on Render
1. Create a GitHub repository and upload the extracted project files.
2. In Render, create **New → Web Service** and connect that repository.
3. Runtime: Python. Build command: `pip install -r requirements.txt`.
4. Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`.
5. Deploy. Open the service URL.

`render.yaml` is also included for Blueprint deployment.

## Model and dataset notes
- Training follows the Lab 06 six-model filter: Cash ads, years 2005–2018, Petrol/CNG, prices 1–40 lakh and mileage 1,000–300,000 km.
- `Civic VTi Oriel Prosmatec` is normalized to `Civic`; model inputs follow the same Lab 06 feature set: `Age`, `KM_k`, `CNG`, and `Model`.
- The supplied dataset's `Age` field is referenced to 2020, so the API calculates `Age = 2020 - year` to match the training data.
- Training/test split: 80/20 with `random_state=42`.
- Test metrics are recorded in `metrics.json`.

## Important limitation
This is an educational estimate, not a professional valuation or a guaranteed live-market price. The source dataset covers a limited selection of models and years and reflects historical listings. Vehicle condition, accident history, maintenance, city and current market conditions are not model inputs. The app only offers the models and input ranges supported by the training data.

Only load `model.joblib` from a trusted source.
