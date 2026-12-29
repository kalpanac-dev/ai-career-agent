import sys

sys.path.insert(0, "src")

from google import genai
from config.settings import settings


client = genai.Client(
    api_key=settings.GEMINI_API_KEY
)

samples = [
    "Hello",
    "I am learning Python.",
    "Authentication and authorization in microservices",
    "def add(a, b): return a + b",
    "నమస్కారం"
]

for text in samples:

    response = client.models.count_tokens(
        model=settings.GEMINI_MODEL,
        contents=text
    )

    print(f"Text: {text}")
    print(f"Characters: {len(text)}")
    print(f"Words: {len(text.split())}")
    print(f"Tokens: {response.total_tokens}")
    print("-" * 40)