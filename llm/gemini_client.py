import time
from google import genai
from google.genai.errors import ClientError, ServerError

from config import GEMINI_API_KEY
from utils.prompts import MEDICAL_SYSTEM_PROMPT
from utils.prescription_prompt import PRESCRIPTION_PROMPT

# ---------------- Gemini Client ----------------
client = genai.Client(api_key=GEMINI_API_KEY)

# Free-tier safe model
MODEL_NAME = "models/gemini-2.5-flash"

# Retry configuration
MAX_RETRIES = 3
INITIAL_DELAY = 2  # seconds


def _call_with_retry(prompt: str) -> str:
    """Helper function to call Gemini API with exponential backoff retry."""
    delay = INITIAL_DELAY
    
    for attempt in range(MAX_RETRIES):
        try:
            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt
            )
            return response.text
        
        except ServerError as e:
            print(f"[RETRY {attempt + 1}/{MAX_RETRIES}] ServerError: {e}")
            if attempt < MAX_RETRIES - 1:
                print(f"Waiting {delay} seconds before retry...")
                time.sleep(delay)
                delay *= 2  # Exponential backoff
            else:
                raise  # Re-raise on final attempt
        
        except ClientError as e:
            # Don't retry client errors, raise immediately
            raise


# ---------------- AI Doctor Chat ----------------
def get_gemini_response(user_input: str, lab_context: str = "") -> str:
    full_prompt = f"""
{MEDICAL_SYSTEM_PROMPT}

LAB REPORT CONTEXT:
{lab_context if lab_context else "No lab reports provided."}

PATIENT INPUT:
{user_input}
"""

    try:
        return _call_with_retry(full_prompt)

    except ServerError as e:
        print(f"[ERROR] get_gemini_response ServerError: {e}")
        return (
            "⚠️ The AI model is currently overloaded.\n\n"
            "Please wait a moment and try again.\n\n"
            "This is a temporary server issue."
        )

    except ClientError as e:
        print(f"[ERROR] get_gemini_response ClientError: {e}")
        if "RESOURCE_EXHAUSTED" in str(e):
            return (
                "⚠️ The AI service has temporarily reached its usage limit.\n\n"
                "Please wait for a short while and try again.\n\n"
                "This is a free-tier limitation and does not affect the system."
            )
        else:
            return "⚠️ An unexpected error occurred while generating the response."


# ---------------- Prescription Generation ----------------
def generate_prescription(user_input: str, lab_context: str = "") -> str:
    full_prompt = f"""
{PRESCRIPTION_PROMPT}

LAB REPORT CONTEXT:
{lab_context if lab_context else "No lab report provided."}

PATIENT SYMPTOMS:
{user_input}
"""

    try:
        return _call_with_retry(full_prompt)

    except ServerError as e:
        print(f"[ERROR] generate_prescription ServerError: {e}")
        return (
            "⚠️ The AI model is currently overloaded.\n\n"
            "Please wait a moment and try generating the prescription again.\n\n"
            "This is a temporary server issue."
        )

    except ClientError as e:
        print(f"[ERROR] generate_prescription ClientError: {e}")
        if "RESOURCE_EXHAUSTED" in str(e):
            return (
                "⚠️ The AI service has temporarily reached its usage limit.\n\n"
                "Please wait a few seconds and try generating the prescription again.\n\n"
                "This is due to free-tier API limits."
            )
        else:
            return "⚠️ An unexpected error occurred while generating the prescription."
