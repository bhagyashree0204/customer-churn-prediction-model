from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI(title="Customer Churn Prediction API")

model = joblib.load("models/best_model.pkl")


class CustomerData(BaseModel):
    age: int
    tenure_months: int
    monthly_charges: float
    total_usage_gb: float
    support_calls: int
    complaints: int
    satisfaction_score: int
    contract_type: int
    payment_method: int
    internet_service: int
    paperless_billing: int


@app.get("/")
def home():
    return {"message": "Customer Churn Prediction API is running"}


@app.post("/predict")
def predict_churn(data: CustomerData):
    input_data = np.array([[ 
        data.age,
        data.tenure_months,
        data.monthly_charges,
        data.total_usage_gb,
        data.support_calls,
        data.complaints,
        data.satisfaction_score,
        data.contract_type,
        data.payment_method,
        data.internet_service,
        data.paperless_billing
    ]])

    probability = model.predict_proba(input_data)[0][1]
    prediction = model.predict(input_data)[0]

    return {
        "churn_prediction": int(prediction),
        "churn_probability": round(float(probability), 2),
        "risk_score": round(float(probability * 100), 2)
    }