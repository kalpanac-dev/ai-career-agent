
import logging

from pydantic import ValidationError

from config.settings import settings
from config.logging_config import configure_logging
from providers.gemini_provider import GeminiProvider
from services.job_analysis_service import JobAnalysisService
from exceptions.llm_errors import LLMProviderError
from models.model_pricing import ModelPricing


logger = logging.getLogger(__name__)


def main():

    configure_logging(settings.LOG_LEVEL)

    try:

        pricing = None

        if (
            settings.GEMINI_INPUT_PRICE_PER_MILLION
            and settings.GEMINI_OUTPUT_PRICE_PER_MILLION
        ):

            pricing = ModelPricing(
                input_price_per_million=(
                    settings.GEMINI_INPUT_PRICE_PER_MILLION
                ),
                output_price_per_million=(
                    settings.GEMINI_OUTPUT_PRICE_PER_MILLION
                ),
                cached_input_price_per_million=(
                    settings.GEMINI_CACHED_INPUT_PRICE_PER_MILLION
                    or None
                )
            )

        provider = GeminiProvider(
            api_key=settings.GEMINI_API_KEY,
            model_name=settings.GEMINI_MODEL,
            pricing=pricing
        )

        service = JobAnalysisService(provider)

        user_input = input("Enter a job description: ")

        job_analysis = service.analyze(user_input)

        print("\nStructured Job Analysis:\n")

        print(
            job_analysis.model_dump_json(indent=2)
        )

    except ValidationError as error:

        print("Validation error:", error)

    except ValueError as error:

        print("Validation error:", error)

    except LLMProviderError as error:

        logger.error("LLM provider failed: %s", error)

        print(
            "Unable to complete job analysis. "
            "Please try again later."
        )

    except Exception as error:

        print("Unable to complete job analysis:", error)


if __name__ == "__main__":
    main()
