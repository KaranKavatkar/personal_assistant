import os
from dotenv import load_dotenv

load_dotenv()

# The first provider with a key is the default. Gemini is first.
PROVIDERS = [
    {"name": "gemini", "type": "gemini", "key": os.getenv("GEMINI_API_KEY"), "model": "gemini-3.5-flash-lite"},
    {"name": "claude", "type": "claude", "key": os.getenv("ANTHROPIC_API_KEY"), "model": "claude-haiku-5-5"},
]