"""Rebuild the saved Drive Files pipeline from the supplied Lab 06 CSV."""
from pathlib import Path
import json
import joblib
import numpy as np
import pandas as pd
import sklearn
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data_pakistan_used_cars_clean.csv"
APP = Path(__file__).resolve().parent / "app"
MODELS = ["Mehran VXR", "Alto", "Cultus VXR", "City IVTEC",
          "Civic VTi Oriel Prosmatec", "Corolla GLI"]

df = pd.read_csv(DATA)
cars = df[
    df["Model"].isin(MODELS)
    & (df["Transaction Type"] == "Cash")
    & df["Year"].between(2005, 2018)
    & df["Fuel"].isin(["Petrol", "CNG"])
    & df["Price_lakh"].between(1, 40)
    & df["KMs Driven"].between(1000, 300000)
].copy()
cars["Model"] = cars["Model"].replace({"Civic VTi Oriel Prosmatec": "Civic"})
cars["KM_k"] = cars["KMs Driven"] / 1000
cars["CNG"] = (cars["Fuel"] == "CNG").astype(int)
X = cars[["Age", "KM_k", "CNG", "Model"]]
y = cars["Price_lakh"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
pre = ColumnTransformer([
    ("numeric", "passthrough", ["Age", "KM_k", "CNG"]),
    ("model", OneHotEncoder(drop="first", handle_unknown="ignore"), ["Model"])
])
model = Pipeline([("preprocess", pre), ("regressor", LinearRegression())])
model.fit(X_train, y_train)
pred = model.predict(X_test)
metrics = {
    "rows_used": int(len(cars)), "train_rows": int(len(X_train)), "test_rows": int(len(X_test)),
    "test_mae_lakh": float(mean_absolute_error(y_test, pred)),
    "test_rmse_lakh": float(np.sqrt(mean_squared_error(y_test, pred))),
    "test_r2": float(r2_score(y_test, pred)),
    "data_filter": "Cash; six Lab 06 models; year 2005–2018; Petrol/CNG; price 1–40 lakh; mileage 1,000–300,000 km"
}
joblib.dump(model, APP / "model.joblib")
(APP / "metrics.json").write_text(json.dumps(metrics, indent=2))
metadata = json.loads((APP / "metadata.json").read_text())
metadata["scikit_learn_version"] = sklearn.__version__
metadata["models"] = sorted(cars["Model"].unique().tolist())
(APP / "metadata.json").write_text(json.dumps(metadata, indent=2))
print(json.dumps(metrics, indent=2))
