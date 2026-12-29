
import os

from dotenv import load_dotenv

load_dotenv()


class Settings:

    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

    GEMINI_MODEL = os.getenv(
        "GEMINI_MODEL",
        "gemini-3.8-flash"
    )

    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

    GEMINI_INPUT_PRICE_PER_MILLION = os.getenv(
        "GEMINI_INPUT_PRICE_PER_MILLION"
    )

    GEMINI_OUTPUT_PRICE_PER_MILLION = os.getenv(
        "GEMINI_OUTPUT_PRICE_PER_MILLION"
    )

    GEMINI_CACHED_INPUT_PRICE_PER_MILLION = os.getenv(
        "GEMINI_CACHED_INPUT_PRICE_PER_MILLION"
    )


settings = Settings()
