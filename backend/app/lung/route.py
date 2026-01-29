from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import joblib
import json
import os
from .preprocess import preprocess_lung
from backend.app.common.config import LUNG_MODEL_PATH, LUNG_FEATURE_PATH

router = APIRouter(prefix="/lung", tags=["Lung Disease"])

# Load model and feature order on startup
try:
    model = joblib.load(LUNG_MODEL_PATH)
    with open(LUNG_FEATURE_PATH, 'r') as f:
        feature_order = json.load(f)
except Exception as e:
    print(f"Error loading Lung model: {e}")
    model = None
    feature_order = []

class LungInput(BaseModel):
    age: int
    gender: int
    smoking: int
    yellow_fingers: int
    anxiety: int
    peer_pressure: int
    chronic_disease: int
    fatigue: int
    allergy: int
    wheezing: int
    alcohol_consuming: int
    coughing: int
    shortness_of_breath: int
    swallowing_difficulty: int
    chest_pain: int

@router.post("/predict")
async def predict(data: LungInput):
    return await lung_predict(data)

async def lung_predict(data: LungInput):
    if model is None:
        raise HTTPException(status_code=500, detail="Lung model not loaded")
    
    try:
        df = preprocess_lung(data.dict(), feature_order)
        prediction_prob = model.predict_proba(df)[0][1]
        confidence = round(float(prediction_prob) * 100, 2)
        
        result = "High Risk" if prediction_prob >= 0.6 else ("Moderate Risk" if prediction_prob >= 0.3 else "Low Risk")
        
        return {
            "disease": "Lung Disease",
            "prediction_result": result,
            "confidence_score": confidence
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
