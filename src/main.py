from config.settings import settings
from providers.gemini_provider import GeminiProvider
from services.job_analysis_service import JobAnalysisService
from pydantic import ValidationError
import logging

from config.logging_config import configure_logging
from exceptions.llm_errors import LLMProviderError
logger = logging.getLogger(__name__)
def main():
    configure_logging(settings.LOG_LEVEL)
    try:
        provider = GeminiProvider(
            api_key=settings.GEMINI_API_KEY,
            model_name=settings.GEMINI_MODEL
        )

        service = JobAnalysisService(provider)

        user_input = input("Enter a job description: ")

        job_analysis = service.analyze(user_input)

        print("\nStructured Job Analysis:\n")
        print(job_analysis.model_dump_json(indent=2))
    except LLMProviderError as error:
        logger.error("LLM provider failed: %s", error)
        print("Unable to complete job analysis. Please try again later.")
    except ValidationError as error:
        print("Invalid structured response:", error)

    except ValueError as error:
        print("Validation error:", error)

    except Exception as error:
        print("Unable to complete job analysis:", error)


if __name__ == "__main__":
    main()