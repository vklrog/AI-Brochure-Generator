import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("Gfapi")

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY not found")
