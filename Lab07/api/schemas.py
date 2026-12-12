from pydantic import BaseModel, Field, ConfigDict

class CarDetails(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    brand: str = Field(min_length=1, max_length=60)
    model: str = Field(min_length=1, max_length=100)
    fuel: str = Field(min_length=1, max_length=30)
    year: int = Field(ge=1980, le=2026)
    km: float = Field(ge=0, le=1_000_000)

class PredictionResponse(BaseModel):
    estimate: float
    currency: str = "PKR"
    unit: str = "lakh"
    warning: str
