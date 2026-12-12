# Pakistan Used Car Price Estimator — Lab 07

This is the complete Lab 07 project. It packages a saved Linear Regression model, a FastAPI service, a browser-based form, the dataset, and the supplied Lab 06/Lab 07 learning files.

## Project files

- `main.py` — single, unambiguous Vercel FastAPI entrypoint (`main:app`).
- `pyproject.toml` — explicitly points Vercel to `main:app`.
- `api/main.py` — homepage, health, options, prediction and docs routes.
- `api/schemas.py`, `api/service.py` — request validation and model service.
- `ui/index.html`, `ui/styles.css`, `ui/app.js` — complete frontend.
- `saved_model/model.joblib` — trained model required at runtime.
- `saved_model/options.json`, `metadata.json`, `metrics.json` — model support files.
- `pakistan_used_cars_clean.csv` — dataset used to train the model.
- `train_model.py` — reproducible model-training script.
- `tests/` — API and frontend smoke tests.
- `source_materials/` — original Lab 06 notebook, Lab 07 slides, and dataset copy.

## Deploy on Vercel (important)

1. Extract this ZIP.
2. Upload the **contents of this folder** to the top level of one Git repository. Do not upload an extra parent folder around these files.
3. Import that repository into Vercel.
4. In Vercel Project Settings → Build & Development Settings, keep the Framework Preset as **Other** or allow automatic Python/FastAPI detection. Do not set a static output directory and do not add a custom build command.
5. Set Root Directory to the repository root — the directory containing `main.py`, `pyproject.toml`, `requirements.txt`, `api/`, `ui/`, and `saved_model/`.
6. Redeploy after the Git push.

Vercel reads `pyproject.toml` and loads `main:app`. The project does not need a separate `vercel.json` rewrite or a separate static hosting server. The FastAPI app serves the homepage and frontend assets itself.

## Local run on Windows

Open Command Prompt in this project folder:

```bat
py -3.12 -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
uvicorn main:app --reload
```

Open `http://127.0.0.1:8000`.

## Routes

- `/` — complete estimator website
- `/health` — health/readiness check (model availability)
- `/options` — supported brand, model and fuel choices
- `/predict` — POST car details and receive an estimate
- `/docs` — interactive API documentation
- `/api` — API information

Example prediction body:

```json
{
  "brand": "Toyota",
  "model": "Corolla GLI",
  "fuel": "Petrol",
  "year": 2016,
  "km": 60000
}
```

## Run tests

```bat
python -m pytest -q
```

The saved model was serialized with scikit-learn 1.8.0, so the dependency file pins the compatible library versions to reduce model-loading compatibility errors. The estimate is educational and is not a guaranteed market valuation.
