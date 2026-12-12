from pathlib import Path
import joblib, json
import pandas as pd

BASE = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE / "saved_model" / "model.joblib"
_model = None
_options = {
    "models":["Mehran VXR","Alto","Cultus VXR","City IVTEC","Civic","Corolla GLI"],
    "years":{"min":2005,"max":2018},
    "km":{"min":1000,"max":300000},
    "fuels":["Petrol","CNG"],
    "cities":['Abbottabad', 'Ali Masjid', 'Askoley', 'Attock', 'Badin', 'Bagh', 'Bahawalnagar', 'Bahawalpur', 'Bela', 'Bhimber', 'Burewala', 'Chilas', 'Chiniot', 'Chitral', 'Dera Ghazi Khan', 'Dera Ismail Khan', 'Faisalabad', 'Gujranwala', 'Gujrat', 'Haripur', 'Hyderabad', 'Islamabad', 'Jhelum', 'Kandhura', 'Karachi', 'Karak', 'Kasur', 'Khairpur', 'Khanewal', 'Khanpur', 'Khaplu', 'Khushab', 'Kohat', 'Lahore', 'Larkana', 'Lasbela', 'Mandi Bahauddin', 'Mardan', 'Mirpur', 'Multan', 'Muzaffarabad', 'Muzaffargarh', 'Nawabshah', 'Nowshera', 'Okara', 'Pakpattan', 'Peshawar', 'Quetta', 'Rahimyar Khan', 'Rawalpindi', 'Sahiwal', 'Sargodha', 'Sheikhüpura', 'Sialkot', 'Sukkur', 'Swabi', 'Swat', 'Tank', 'Vehari', 'Wah'],
    "conditions":['New', 'Used']
}

def _load():
    global _model
    if _model is None:
        if not MODEL_PATH.exists():
            raise RuntimeError("Saved model file is missing.")
        _model = joblib.load(MODEL_PATH)
    return _model

def model_status():
    try:
        _load()
        return True
    except Exception:
        return False

def get_options():
    return _options

def predict_price(payload):
    model = _load()
    age = 2020 - payload.year
    km_k = payload.km / 1000.0
    cng = 1 if payload.fuel == "CNG" else 0
    row = pd.DataFrame([{"Age":age,"KM_k":km_k,"CNG":cng,"Model":payload.model}])
    value = float(model.predict(row)[0])
    value = max(0.0, value)
    warning = "Estimate is based on the Lab 06 training data and is not a guaranteed market price."
    return {"estimate_lakh":round(value,2),"estimate_pkr":int(round(value*100000)),"currency":"PKR","unit":"lakh","warning":warning}
