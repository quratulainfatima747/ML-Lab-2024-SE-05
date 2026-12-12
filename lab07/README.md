# Pakistan Used Car Price Estimator — Lab 06 + Lab 07

This repository contains a deployable FastAPI website. It follows the Lab 06 selected-car dataset filtering and feature design, and the Lab 07 workflow: save the fitted pipeline with joblib, serve it through FastAPI, and connect a simple HTML/CSS/JavaScript form.

## Dataset / model
- Original dataset: `source_materials/pakistan_used_cars_clean.csv`
- Lab 06 notebook and Lab 07 slide deck are retained in `source_materials/`.
- Models: Mehran VXR, Alto, Cultus VXR, City IVTEC, Civic, Corolla GLI.
- Features: `Age`, `KM_k`, `CNG`, and one-hot encoded `Model` (drop-first baseline).
- Filter: Cash, years 2005–2018, Petrol/CNG, Price_lakh 1–40, mileage 1,000–300,000.
- Evaluation: 3,828 rows; MAE 1.243 lakh; RMSE 1.831 lakh; R² 0.897.

## Deploy to Vercel
1. Extract this ZIP.
2. Upload the **contents of this folder** to the GitHub repository root (not the outer folder).
3. In Vercel, import that GitHub repository.
4. Set Root Directory to repository root. Do not add a custom build command or output directory.
5. Deploy using the included `pyproject.toml` and `.python-version`.

## Verify after deployment
- `/` — website
- `/health` — API/model readiness
- `/options` — supported form choices
- `/docs` — FastAPI interactive docs
- `POST /predict` — estimate endpoint

The website calls relative API paths on the same origin, so no separate API domain, CORS configuration, API key, or external API is required.
https://driveeefile.vercel.app/


## Additional listing details
The form also collects registered city and vehicle condition (New/Used) to make the listing details more complete. These two fields are accepted by the API but are not model inputs, because the saved Lab 06 model was trained on model, age, mileage and Petrol/CNG fuel encoding only. Fuel choices remain Petrol and CNG to match the trained model; Hybrid, Diesel and LPG are present in the source dataset but are not supported by this trained estimator.
