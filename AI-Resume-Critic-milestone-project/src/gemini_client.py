import os
from dotenv import load_dotenv
from google import genai

# Load environment variables from .env file
load_dotenv()


def get_gemini_client():
    """
    Initializes and returns the Gemini client using the GEMINI_API_KEY environment variable.
    Uses the modern `google-genai` SDK.
    
    Raises:
        ValueError: If GEMINI_API_KEY is missing or unconfigured.
    """
    api_key = os.getenv("GEMINI_API_KEY")
    
    if not api_key or api_key.strip() == "" or api_key == "your_gemini_api_key_here":
        raise ValueError(
            "GEMINI_API_KEY is missing or set to default placeholder in .env file."
        )
    
    # Initialize client with modern google-genai package
    client = genai.Client(api_key=api_key)
    return client

