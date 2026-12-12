from pathlib import Path
import json
import pandas as pd
import joblib
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "pakistan_used_cars_clean.csv"
MODEL_DIR = ROOT / "saved_model"
MODEL_DIR.mkdir(exist_ok=True)

CATEGORICAL = ["Brand", "Model", "Fuel"]
NUMERIC = ["Year", "KMs Driven"]
FEATURES = CATEGORICAL + NUMERIC
TARGET = "Price_lakh"

def main():
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")
    df = pd.read_csv(DATA_PATH)
    required = FEATURES + [TARGET]
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(f"Dataset is missing required columns: {missing}")

    data = df[required].copy()
    for col in NUMERIC + [TARGET]:
        data[col] = pd.to_numeric(data[col], errors="coerce")
    data = data.dropna(subset=["Brand", "Model", "Fuel", "Year", TARGET])
    data = data[(data[TARGET] > 0) & (data[TARGET] <= 200)]
    data = data[(data["Year"] >= 1980) & (data["Year"] <= 2026)]
    data = data[data["KMs Driven"].isna() | ((data["KMs Driven"] >= 0) & (data["KMs Driven"] <= 1_000_000))]
    if len(data) < 20:
        raise ValueError("Not enough valid rows to train the model.")

    X = data[FEATURES]
    y = data[TARGET]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    numeric_pipe = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
    ])
    categorical_pipe = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("onehot", OneHotEncoder(handle_unknown="ignore")),
    ])
    preprocessor = ColumnTransformer([
        ("numeric", numeric_pipe, NUMERIC),
        ("categorical", categorical_pipe, CATEGORICAL),
    ])
    model = Pipeline([
        ("preprocessor", preprocessor),
        ("regressor", LinearRegression()),
    ])
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    metrics = {
        "rows_used": int(len(data)),
        "test_rows": int(len(y_test)),
        "mae_lakh": round(float(mean_absolute_error(y_test, pred)), 4),
        "rmse_lakh": round(float(mean_squared_error(y_test, pred) ** 0.5), 4),
        "r2": round(float(r2_score(y_test, pred)), 4),
        "target": "Price_lakh (PKR lakh)",
        "features": FEATURES,
        "algorithm": "Linear Regression",
    }
    joblib.dump(model, MODEL_DIR / "model.joblib")
    (MODEL_DIR / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")

    options = {}
    for col in CATEGORICAL:
        options[col] = sorted(data[col].dropna().astype(str).unique().tolist())
    options["Brand_Model"] = {
        str(brand): sorted(group["Model"].dropna().astype(str).unique().tolist())
        for brand, group in data.groupby("Brand")
    }
    (MODEL_DIR / "options.json").write_text(json.dumps(options, indent=2), encoding="utf-8")
    metadata = {
        "model_name": "Pakistan Used Car Price Estimator",
        "algorithm": "Linear Regression",
        "target": TARGET,
        "currency": "PKR",
        "unit": "lakh",
        "features": FEATURES,
        "training_rows": int(len(data)),
    }
    (MODEL_DIR / "metadata.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    print(json.dumps(metrics, indent=2))

if __name__ == "__main__":
    main()
