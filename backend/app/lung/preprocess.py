import pandas as pd

def preprocess_lung(data: dict, feature_order: list) -> pd.DataFrame:
    """
    Transforms input dictionary into a formatted DataFrame for Lung Cancer model.
    """
    # Logic extracted from main.py
    input_dict = {
        "gender": data["gender"],
        "age": data["age"],
        "smoking": data["smoking"],
        "yellow_fingers": data["yellow_fingers"],
        "anxiety": data["anxiety"],
        "peer_pressure": data["peer_pressure"],
        "chronic_disease": data["chronic_disease"],
        "fatigue": data["fatigue"],
        "allergy": data["allergy"],
        "wheezing": data["wheezing"],
        "alcohol_consuming": data["alcohol_consuming"],
        "coughing": data["coughing"],
        "shortness_of_breath": data["shortness_of_breath"],
        "swallowing_difficulty": data["swallowing_difficulty"],
        "chest_pain": data["chest_pain"]
    }

    df = pd.DataFrame([input_dict])
    # Ensure proper column order
    df = df[feature_order]
    return df
