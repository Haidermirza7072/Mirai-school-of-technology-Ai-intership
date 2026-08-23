import json
from src.gemini_client import get_gemini_client
from src.prompts import build_resume_critic_prompt
from src.utils import validate_inputs, clean_json_response, validate_json_structure


def extract_text_from_file(file_path: str) -> str:
    """
    Placeholder function to extract text from resume files (PDF/DOCX/TXT).
    Will be implemented in future phases.
    """
    pass


def analyze_resume(resume_text: str, job_description: str) -> dict:
    """
    Sends resume and target job description to Gemini AI for analysis.
    Returns structured JSON output dictionary.
    """
    if not validate_inputs(resume_text, job_description):
        return {
            "error": True,
            "message": "Both resume text and target job description are required."
        }
    
    try:
        # Initialize Gemini Client
        client = get_gemini_client()
    except ValueError as e:
        return {
            "error": True,
            "message": str(e)
        }
    except Exception:
        return {
            "error": True,
            "message": "Failed to initialize Gemini API client. Please check your configuration."
        }

    # Build system & user prompt
    prompt = build_resume_critic_prompt(resume_text, job_description)

    try:
        # Call Gemini API with JSON output configuration using modern google-genai package
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config={"response_mime_type": "application/json"}
        )
        
        if not response or not response.text:
            return {
                "error": True,
                "message": "Gemini returned an empty response. Please try again."
            }

        # Clean Markdown code fences and parse JSON
        cleaned_json_str = clean_json_response(response.text)
        result_data = json.loads(cleaned_json_str)

        # Validate JSON keys
        if not validate_json_structure(result_data):
            return {
                "error": True,
                "message": "Gemini response structure was missing expected analysis fields. Please try again."
            }

        return result_data

    except json.JSONDecodeError:
        return {
            "error": True,
            "message": "Failed to parse structured JSON from Gemini response. Please try again."
        }
    except Exception:
        # User-friendly error message without leaking sensitive API secrets
        return {
            "error": True,
            "message": "Something went wrong while contacting Gemini. Please try again."
        }
