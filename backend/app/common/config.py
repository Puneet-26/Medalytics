import os
from dotenv import load_dotenv

load_dotenv()

# Base paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Diabetes Model Settings
DIABETES_MODEL_PATH = os.path.join(BASE_DIR, "diabetes", "model.pkl")
DIABETES_FEATURE_PATH = os.path.join(BASE_DIR, "diabetes", "feature_order.pkl")

# Lung Model Settings
LUNG_MODEL_PATH = os.path.join(BASE_DIR, "lung", "model.pkl")
LUNG_FEATURE_PATH = os.path.join(BASE_DIR, "lung", "feature_order.json")

# Kidney (CKD) Model Settings
KIDNEY_MODEL_PATH = os.path.join(BASE_DIR, "kidney", "model.pkl")
KIDNEY_FEATURE_PATH = os.path.join(BASE_DIR, "kidney", "feature_order.json")

# AI Settings
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
DIETARY_MODEL = os.getenv("DIETARY_MODEL", "gemini-1.5-flash")
