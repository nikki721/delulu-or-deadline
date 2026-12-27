"""Local settings for the future LLM integration."""

import os

from dotenv import load_dotenv


def load_settings() -> tuple[str, str]:
    load_dotenv(".env", override=False)
    api_key = os.getenv("GROQ_API_KEY","").strip()
    if not api_key:
        raise ValueError("api key not found")
    model = os.getenv("GROQ_MODEL","").strip()
    if not model:
        raise ValueError("Model not found")
    
    return api_key,model
