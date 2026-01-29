from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import joblib
import os
import json
from .preprocess import preprocess_diabetes
from backend.app.common.config import DIABETES_MODEL_PATH, DIABETES_FEATURE_PATH

router = APIRouter(prefix="/diabetes", tags=["Diabetes"])

# Load model and feature order once at startup
try:
    model = joblib.load(DIABETES_MODEL_PATH)
    feature_order = joblib.load(DIABETES_FEATURE_PATH)
except Exception as e:
    print(f"Error loading Diabetes model: {e}")
    model = None
    feature_order = []

class DiabetesInput(BaseModel):
    age: int
    gender: str
    height: float
    weight: float
    physical_activity_level: str
    daily_steps: int = 5000
    diet_quality: str
    sleep_duration: float
    stress_level: str
    family_history: str
    polyuria: str
    polydipsia: str
    sudden_weight_loss: str
    polyphagia: str
    visual_blurring: str

@router.post("/predict")
async def predict(data: DiabetesInput):
    return await diabetes_predict(data)

async def diabetes_predict(data: DiabetesInput):
    if model is None:
        raise HTTPException(status_code=500, detail="Diabetes model not loaded")
    
    # Calculate BMI as part of preprocessing logic
    height_m = data.height / 100.0
    bmi = data.weight / (height_m * height_m)
    
    # Convert Pydantic model to dict for preprocessor
    full_data = data.dict()
    full_data["bmi"] = bmi
    
    try:
        df = preprocess_diabetes(full_data, feature_order)
        prediction_prob = model.predict_proba(df)[0][1]
        confidence = round(float(prediction_prob) * 100, 2)
        
        result = "High Risk" if prediction_prob >= 0.6 else ("Moderate Risk" if prediction_prob >= 0.3 else "Low Risk")
        
        return {
            "disease": "Diabetes",
            "prediction_result": result,
            "confidence_score": confidence
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
