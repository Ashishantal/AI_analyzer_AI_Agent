import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

def check_gemini_api_key():
    if not GEMINI_API_KEY:
        raise ValueError(" dikat h GEMINI_API_KEY not set ")

def validate_api_key(request):
    """Check if client sent correct API"""
    client_key = request.headers.get("X-API-KEY")or request.args.get("apikey")
    return client_key == GEMINI_API_KEY