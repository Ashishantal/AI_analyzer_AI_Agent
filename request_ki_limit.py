import time
import os
from dotenv import load_dotenv

load_dotenv()


token = {}
token_capacity = 5
token_fill_rate = 1.0  # tokens per second

def limit(GEMINI_API_KEY):
    now = time.time()
    if GEMINI_API_KEY not in token:
        token[GEMINI_API_KEY] = {
            "tokens": token_capacity,
            "last_checked": now
        }
    elapsed = now - token[GEMINI_API_KEY]["last_checked"]
    tokens_to_add = int(elapsed * token_fill_rate)
    
    if tokens_to_add > 0:
        token[GEMINI_API_KEY]["tokens"] = min(
            token_capacity,
            token[GEMINI_API_KEY]["tokens"] + tokens_to_add
        )
        token[GEMINI_API_KEY]["last_checked"] = now

    if token[GEMINI_API_KEY]["tokens"] > 0:
        token[GEMINI_API_KEY]["tokens"] -= 1
        return False  

    return True