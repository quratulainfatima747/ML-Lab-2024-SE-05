from pydantic import BaseModel, Field, ConfigDict, field_validator

class CarRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    model: str = Field(min_length=1, max_length=80)
    year: int = Field(ge=2005, le=2018)
    km: float = Field(gt=0, le=300000)
    fuel: str = Field(min_length=1, max_length=20)

    @field_validator("km")
    @classmethod
    def valid_km(cls, value):
        if not 1000 <= value <= 300000:
            raise ValueError("Mileage must be between 1,000 and 300,000 km.")
        return value

    @field_validator("fuel")
    @classmethod
    def valid_fuel(cls, value):
        if value not in {"Petrol", "CNG"}:
            raise ValueError("Fuel must be Petrol or CNG.")
        return value
