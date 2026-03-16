from typing import List

from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI(title="House Price Prediction Service")


class HouseFeatures(BaseModel):
    """Input schema for house features.

    For now this is a simple placeholder. You can adjust the fields
    to match your dataset later.
    """

    area: float
    bedrooms: int
    bathrooms: int
    age: int


class PredictionResponse(BaseModel):
    predicted_price: float


@app.get("/")
def read_root():
    return {"message": "House Price Prediction Service is running"}


@app.post("/predict", response_model=PredictionResponse)
def predict_price(features: HouseFeatures):
    # Dummy baseline model: this is just a placeholder formula.
    # Replace later with a trained ML model loaded from disk.
    price = (
        1000 * features.area
        + 50000 * features.bedrooms
        + 30000 * features.bathrooms
        - 1000 * features.age
    )
    return PredictionResponse(predicted_price=price)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
