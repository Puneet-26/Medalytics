from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import joblib
import json
import os
from .preprocess import preprocess_kidney
from backend.app.common.config import KIDNEY_MODEL_PATH, KIDNEY_FEATURE_PATH

router = APIRouter(prefix="/kidney", tags=["Kidney Disease"])

# Load model and feature order on startup
try:
    model = joblib.load(KIDNEY_MODEL_PATH)
    with open(KIDNEY_FEATURE_PATH, 'r') as f:
        feature_order = json.load(f)
except Exception as e:
    print(f"Error loading Kidney model: {e}")
    model = None
    feature_order = []

class KidneyInput(BaseModel):
    Age: int
    BMI: float
    SystolicBP: int
    Gender: int
    SocioeconomicStatus: int
    EducationLevel: int
    Smoking: int
    AlcoholConsumption: float
    PhysicalActivity: float
    DietQuality: str
    FamilyHistoryKidneyDisease: int
    FamilyHistoryHypertension: int
    FamilyHistoryDiabetes: int
    PreviousAcuteKidneyInjury: int
    UrinaryTractInfections: int

@router.post("/predict")
async def predict(data: KidneyInput):
    return await kidney_predict(data)

async def kidney_predict(data: KidneyInput):
    if model is None:
        raise HTTPException(status_code=500, detail="Kidney model not loaded")
    
    try:
        df = preprocess_kidney(data.dict(), feature_order)
        prediction_prob = model.predict_proba(df)[0][1]
        confidence = round(float(prediction_prob) * 100, 2)
        
        result = "High Risk" if prediction_prob >= 0.6 else ("Moderate Risk" if prediction_prob >= 0.25 else "Low Risk")
        
        return {
            "disease": "Kidney Disease",
            "prediction_result": result,
            "confidence_score": confidence
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
