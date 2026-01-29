import os
from dotenv import load_dotenv

load_dotenv()

# Canopy Wave Config
CANOPY_API_KEY = os.getenv("CANOPY_API_KEY")
CANOPY_BASE_URL = "https://inference.canopywave.io/v1/chat/completions"

DEFAULT_MODEL = "moonshotai/kimi-k2-thinking"
DEFAULT_TEMPERATURE = 0.7





