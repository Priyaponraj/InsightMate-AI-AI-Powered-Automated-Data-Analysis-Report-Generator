
import os
import json

from dotenv import load_dotenv
from google import genai

from prompt_templates import get_analysis_prompt

# Load environment variables
load_dotenv()


# Model configuration
MODEL_NAME = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.5-flash-lite"
)


# ==========================================
# 1. CREATE GEMINI CLIENT
# ==========================================

def get_gemini_client():

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError(
            "GEMINI_API_KEY is missing. "
            "Please add it to your .env file."
        )

    client = genai.Client(api_key=api_key)

    return client


# ==========================================
# 2. GENERATE AI RESPONSE
# ==========================================

def generate_ai_response(prompt):

    try:

        client = get_gemini_client()

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        if not response.text:
            return "Gemini did not generate a response."

        return response.text

    except Exception as e:

        return f"Unable to generate AI response: {e}"


# ==========================================
# 3. EXPLAIN ANALYSIS FINDINGS
# ==========================================

def explain_analysis_findings(findings):

    if "error" in findings:
        return findings["error"]

    prompt = get_analysis_prompt(findings)

    return generate_ai_response(prompt)