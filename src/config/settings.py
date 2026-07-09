from dotenv import load_dotenv
import os

load_dotenv()

# ====================================
# API Keys
# ====================================

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
VENICE_API_KEY = os.getenv("VENICE_API_KEY")

if not GEMINI_API_KEY:
    raise RuntimeError("GEMINI_API_KEY not found in .env")

if not VENICE_API_KEY:
    raise RuntimeError("VENICE_API_KEY not found in .env")

# ====================================
# Default Models
# ====================================

DEFAULT_GEMINI_MODEL = "gemini-2.5-flash"
DEFAULT_VENICE_MODEL = "llama-3.3-70b"
DEFAULT_IMAGE_MODEL = "z-image-turbo"