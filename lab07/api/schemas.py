from pydantic import BaseModel, Field
from typing import Literal

class PredictRequest(BaseModel):
    model: Literal["Mehran VXR","Alto","Cultus VXR","City IVTEC","Civic","Corolla GLI"]
    year: int = Field(ge=2005, le=2018)
    km: float = Field(ge=1000, le=300000)
    fuel: Literal["Petrol","CNG"]
    registered_city: str = "Karachi"
    condition: Literal["New","Used"] = "Used"

class PredictResponse(BaseModel):
    estimate_lakh: float
    estimate_pkr: int
    currency: str = "PKR"
    unit: str = "lakh"
    warning: str
