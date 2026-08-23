import json
import re

# Helper and utility functions for AI Resume Critic


def validate_inputs(resume_text: str, job_description: str) -> bool:
    """
    Validates that both resume text and job description are provided and non-empty.
    """
    if not resume_text or not isinstance(resume_text, str) or not resume_text.strip():
        return False
    if not job_description or not isinstance(job_description, str) or not job_description.strip():
        return False
    return True


def clean_text(text: str) -> str:
    """
    Basic text cleaning helper (removes extra whitespace).
    """
    if not text or not isinstance(text, str):
        return ""
    return " ".join(text.split())


def clean_json_response(response_text: str) -> str:
    """
    Accepts Gemini's text response, strips Markdown code fences (e.g. ```json ... ```),
    and returns the surrounding whitespace-cleaned JSON string.
    """
    if not response_text or not isinstance(response_text, str):
        return ""
    text = response_text.strip()
    text = re.sub(r"^```(?:json)?\s*", "", text, flags=re.IGNORECASE)
    text = re.sub(r"\s*```$", "", text)
    return text.strip()


def validate_json_structure(data: dict) -> bool:
    """
    Validates that the parsed dictionary contains all required top-level keys.
    """
    required_keys = [
        "overall_score",
        "ats_score",
        "summary",
        "strengths",
        "missing_keywords",
        "weak_bullets",
        "critical_gaps",
        "actionable_improvements",
        "tech_roast"
    ]
    if not isinstance(data, dict):
        return False
    return all(key in data for key in required_keys)
