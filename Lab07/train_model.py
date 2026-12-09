from pathlib import Path
import pandas as pd, joblib, json, numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

ROOT=Path(__file__).resolve().parent
df=pd.read_csv(ROOT/"pakistan_used_cars_clean.csv")
models=['Mehran VXR','Alto','Cultus VXR','City IVTEC','Civic VTi Oriel Prosmatec','Corolla GLI']
cars=df[(df.Model.isin(models))&(df["Transaction Type"].eq("Cash"))&
        df.Year.between(2005,2018)&df.Fuel.isin(["Petrol","CNG"])&
        df.Price_lakh.between(1,40)&df["KMs Driven"].between(1000,300000)].copy()
cars["Model"]=cars["Model"].replace({"Civic VTi Oriel Prosmatec":"Civic"})
cars["KM_k"]=cars["KMs Driven"]/1000
cars["CNG"]=(cars.Fuel=="CNG").astype(int)
X=cars[["Age","KM_k","CNG","Model"]]; y=cars.Price_lakh
X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=.2,random_state=42)
prep=ColumnTransformer([("num",SimpleImputer(strategy="median"),["Age","KM_k","CNG"]),
                        ("model",OneHotEncoder(handle_unknown="ignore"),["Model"])])
pipe=Pipeline([("prepare",prep),("regressor",LinearRegression())]).fit(X_train,y_train)
pred=pipe.predict(X_test); joblib.dump(pipe,ROOT/"model.joblib")
metrics={"rows_used":len(cars),"test_mae_lakh":mean_absolute_error(y_test,pred),
         "test_rmse_lakh":np.sqrt(mean_squared_error(y_test,pred)),"test_r2":r2_score(y_test,pred)}
(ROOT/"metrics.json").write_text(json.dumps(metrics,indent=2))
print(metrics)
