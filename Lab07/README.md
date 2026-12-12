# Pakistan Used Car Price Estimator — Full Working Project

This is the complete application package. It intentionally excludes the Lab 07 PPT/presentation.

## Included

- Full cleaned dataset (`pakistan_used_cars_clean.csv`)
- Saved trained model (`saved_model/model.joblib`)
- Model options, metadata, and evaluation metrics
- FastAPI backend with homepage, health, options, and prediction routes
- Complete frontend (`ui/index.html`, `ui/styles.css`, `ui/app.js`)
- Training script (`train_model.py`)
- Lab 06 starter notebook (`learning_materials/Lab06_Starter.ipynb`)
- Automated API/frontend tests (`tests/`)
- Runtime and development dependency files
- Vercel FastAPI entrypoint configuration (`pyproject.toml`)

## IMPORTANT: correct GitHub/Vercel upload

Vercel does not run the ZIP by opening its URL. Extract this ZIP first, then upload the **contents of this folder** directly to the top level (root) of a GitHub repository. Do not put them inside another nested project folder.

The GitHub repository root must directly show:

```text
main.py
service.py
pyproject.toml
requirements.txt
pakistan_used_cars_clean.csv
saved_model/
ui/
```

In Vercel, import that GitHub repository and set **Root Directory** to `.` (repository root). Do not select `ui`, `backend`, or any nested folder as the root. No PPT is required.

## Vercel entrypoint

`pyproject.toml` declares:

```toml
[tool.vercel]
entrypoint = "main:app"
```

There is one FastAPI app, defined as `app` in the root `main.py`.

## Routes

- `/` — complete estimator website
- `/health` — checks model and options load
- `/options` — dropdown values
- `/predict` — predicts estimated price
- `/docs` — FastAPI interactive API docs
- `/api` — API information

## Run locally (Windows)

From the extracted project root in Command Prompt:

```bat
py -3.12 -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements-dev.txt
python -m pytest -q
uvicorn main:app --reload
```

Open `http://127.0.0.1:8000`.

## Retrain the model (optional)

```bat
python train_model.py
```

The script reads the included CSV and refreshes the model, options, metrics, and metadata in `saved_model/`.

## Estimate disclaimer

This is an educational estimate in PKR lakh, not a guaranteed market valuation. Actual prices vary with condition, location, documents, variant, and negotiation.
