import pandas as pd

def preprocess_kidney(data: dict, feature_order: list) -> pd.DataFrame:
    """
    Transforms input dictionary into a formatted DataFrame for CKD model.
    """
    # Mapping to strings for categorical features (OneHotEncoder in model Pipeline handles them)
    gender_map = {0: "Male", 1: "Female"}
    yes_no_map = {0: "No", 1: "Yes"}
    ses_map = {0: "Low", 1: "Middle", 2: "High"}
    edu_map = {0: "None", 1: "High School", 2: "University", 3: "Graduate"}
    
    input_dict = {
        "Age": data["Age"],
        "BMI": data["BMI"],
        "SystolicBP": data["SystolicBP"],
        "Gender": gender_map.get(data["Gender"], "Male"),
        "SocioeconomicStatus": ses_map.get(data["SocioeconomicStatus"], "Low"),
        "EducationLevel": edu_map.get(data["EducationLevel"], "None"),
        "Smoking": yes_no_map.get(data["Smoking"], "No"),
        "AlcoholConsumption": data["AlcoholConsumption"],
        "PhysicalActivity": data["PhysicalActivity"],
        "DietQuality": data["DietQuality"],
        "FamilyHistoryKidneyDisease": yes_no_map.get(data["FamilyHistoryKidneyDisease"], "No"),
        "FamilyHistoryHypertension": yes_no_map.get(data["FamilyHistoryHypertension"], "No"),
        "FamilyHistoryDiabetes": yes_no_map.get(data["FamilyHistoryDiabetes"], "No"),
        "PreviousAcuteKidneyInjury": yes_no_map.get(data["PreviousAcuteKidneyInjury"], "No"),
        "UrinaryTractInfections": yes_no_map.get(data["UrinaryTractInfections"], "No")
    }
    
    df = pd.DataFrame([input_dict])
    df = df[feature_order]
    return df
