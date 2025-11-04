import os
from dotenv import load_dotenv

load_dotenv()

# API Keys
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

# Groq Model Configuration (all free!)
MODEL_NAME = "llama-3.3-70b-versatile"  # Best for reasoning
# Alternatives:
# "mixtral-8x7b-32768" - Large context
# "llama-3.1-70b-versatile" - Very reliable
# "llama-3.1-8b-instant" - Ultra fast

TEMPERATURE = 0.7

# Agent Settings
MAX_ITERATIONS = 10
RESEARCH_DEPTH = 3
MAX_SEARCH_RESULTS = 5

# Validate keys
if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found in .env file")
if not TAVILY_API_KEY:
    raise ValueError("TAVILY_API_KEY not found in .env file")

print(f"✅ Config loaded: Using {MODEL_NAME}")
