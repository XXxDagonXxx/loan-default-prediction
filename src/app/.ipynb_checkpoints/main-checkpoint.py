from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd

# Load trained pipeline
model = joblib.load("models/loan_model.joblib")

app = FastAPI(title="Loan Default Prediction API")


# ---------------------------
# Define Input Schema
# ---------------------------

class LoanInput(BaseModel):
    Age: float
    Income: float
    LoanAmount : float
    CreditScore: float
    # 🔴 Add ALL feature columns except target


# ---------------------------
# Root Endpoint
# ---------------------------

@app.get("/")
def home():
    return {"message": "Loan Default Prediction API Running"}


# ---------------------------
# Prediction Endpoint
# ---------------------------

@app.post("/predict")
def predict(data: LoanInput):

    # Convert input to dataframe
    input_df = pd.DataFrame([data.dict()])

    # Prediction
    prediction = model.predict(input_df)[0]
    probability = model.predict_proba(input_df)[0][1]

    return {
        "prediction": int(prediction),
        "default_probability": float(probability)
    }
