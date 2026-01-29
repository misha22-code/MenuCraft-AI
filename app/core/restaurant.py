import requests
import json
from app.config import (
    CANOPY_API_KEY,
    CANOPY_BASE_URL,
    DEFAULT_MODEL
)

class RestaurantGenerator:
    def __init__(self, temperature: float):
        self.api_key = CANOPY_API_KEY
        self.temperature = temperature

    def generate(self, cuisine: str) -> dict:
        prompt = f"""
You are a JSON API.

Create a complete restaurant concept for {cuisine} cuisine.

Respond ONLY with valid JSON.
No markdown.
No explanation.

Format:
{{
  "restaurant_name": "string",
  "tagline": "string",
  "menu": [
    "item 1",
    "item 2",
    "item 3",
    "item 4",
    "item 5",
    "item 6",
    "item 7",
    "item 8"
  ]
}}
"""

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": DEFAULT_MODEL,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": self.temperature,
            "max_tokens": 800
        }

        response = requests.post(
            CANOPY_BASE_URL,
            headers=headers,
            json=payload,
            timeout=60
        )

        data = response.json()

        # --- Error handling ---
        if "error" in data:
            raise Exception(data["error"].get("message", "Canopy API error"))

        if "choices" not in data or not data["choices"]:
            raise Exception("No response from model")

        message = data["choices"][0].get("message")
        if not message or "content" not in message:
            raise Exception("Model returned empty content")

        content = message["content"]

        try:
            return json.loads(content)
        except json.JSONDecodeError:
            raise Exception(f"Invalid JSON returned:\n{content}")
