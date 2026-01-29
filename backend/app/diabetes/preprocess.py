import pandas as pd
import joblib

def preprocess_diabetes(data: dict, feature_order: list) -> pd.DataFrame:
    """
    Transforms input dictionary into a formatted DataFrame ready for the Diabetes model.
    """
    binary_map = {"No": 0, "no": 0, "Yes": 1, "yes": 1}
    gender_map = {"Female": 0, "Male": 1}
    level_map = {"Low": 1, "Moderate": 2, "High": 3}

    def map_categorical(value, mapping):
        if value in mapping:
            return mapping[value]
        # Handle already numeric values if they happen to come through
        if isinstance(value, (int, float)):
            return value
        return 0

    input_dict = {
        "age": data["age"],
        "gender": map_categorical(data["gender"], gender_map),
        "bmi": data["bmi"],
        "polyuria": map_categorical(data["polyuria"], binary_map),
        "polydipsia": map_categorical(data["polydipsia"], binary_map),
        "sudden_weight_loss": map_categorical(data["sudden_weight_loss"], binary_map),
        "polyphagia": map_categorical(data["polyphagia"], binary_map),
        "visual_blurring": map_categorical(data["visual_blurring"], binary_map),
        "physical_activity_level": map_categorical(data["physical_activity_level"], level_map),
        "daily_steps": data.get("daily_steps", 5000),
        "sleep_duration": data["sleep_duration"],
        "stress_level": map_categorical(data["stress_level"], level_map),
        "diet_quality": map_categorical(data["diet_quality"], level_map),
        "family_history_binary": map_categorical(data["family_history"], binary_map),
    }

    df = pd.DataFrame([input_dict])
    # Ensure proper column order as per the training phase
    df = df[feature_order]
    return df
