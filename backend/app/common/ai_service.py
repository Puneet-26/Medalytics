import google.generativeai as genai
from backend.app.common.config import GEMINI_API_KEY, DIETARY_MODEL
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)
else:
    logger.warning("GEMINI_API_KEY not found in environment variables.")

def get_dietary_suggestions(disease_type: str, risk_score: float, inputs: dict):
    """
    Generate personalized dietary suggestions using Google Gemini AI.
    """
    if not GEMINI_API_KEY:
        return "AI suggestions are currently unavailable. Please configure the Gemini API key."

    try:
        model = genai.GenerativeModel(DIETARY_MODEL)
        
        # Determine the appropriate specialist
        specialist = "Nephrologist" if "Kidney" in disease_type else "Diabetologist" if "Diabetes" in disease_type else "Pulmonologist"
        
        prompt = f"""
        You are a clinical nutrition expert. A patient has a {risk_score}% risk for {disease_type}.
        Patient Data: {inputs}
        
        STRUCTURE YOUR ENTIRE RESPONSE AS FOLLOWS:
        
        1. FIRST SENTENCE: Start with a clear clinical directive: "Based on your results, we strongly recommend you consult a {specialist} for a comprehensive evaluation."
        
        2. HEALTH INSIGHT: Provide 1-2 sentences explaining why their specific profile (from the data) led to this risk score.
        
        3. DIETARY ADDITIONS (Structured):
           - [Item 1]: Why it helps.
           - [Item 2]: Why it helps.
        
        4. WHAT TO AVOID (Structured):
           - [Item 1]: Why it's risky for them.
           - [Item 2]: Why it's risky for them.
        
        Keep the tone professional and urgent but supportive. Use bullet points.
        """
        
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        logger.error(f"Error generating AI suggestions: {e}")
        return "The AI agent is currently busy. Please try again later for your personalized plan."
