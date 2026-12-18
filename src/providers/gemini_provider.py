
from google import genai
from google.genai import errors
from google.genai import types
import logging
from .base import LLMProvider
from exceptions.llm_errors import (
    RetryableLLMError,
    NonRetryableLLMError
)
from utils.retry import execute_with_retry

logger = logging.getLogger(__name__)
class GeminiProvider(LLMProvider):

    def __init__(self, api_key: str, model_name: str):
        self.client = genai.Client(
            api_key=api_key,
            http_options=types.HttpOptions(
                retry_options=types.HttpRetryOptions(
                    attempts=1
                )
            )
        )
        self.model_name = model_name

    def generate(
        self,
        system_prompt: str,
        user_input: str,
        response_schema: dict | None = None
    ) -> str:

        request = {
            "model": self.model_name,
            "system_instruction": system_prompt,
            "input": user_input
        }

        if response_schema is not None:
            request["response_format"] = {
                "type": "text",
                "mime_type": "application/json",
                "schema": response_schema
            }

        return execute_with_retry(
            lambda: self._execute_request(request)
        )

    def _execute_request(self, request: dict) -> str:

        logger.info(
            "Sending request to Gemini model: %s",
            self.model_name
        )

        try:
            interaction = self.client.interactions.create(
                **request
            )

        except errors.APIError as error:

            logger.warning(
                "Gemini API returned status code: %s",
                error.code
            )

            if error.code in (408, 500, 502, 503, 504):
                raise RetryableLLMError(
                    f"Temporary Gemini API error: {error.code}"
                ) from error

            raise NonRetryableLLMError(
                f"Gemini API error: {error.code}"
            ) from error

        if not interaction.output_text:
            raise NonRetryableLLMError(
                "Gemini returned an empty response."
            )

        logger.info("Gemini response received")

        return interaction.output_text
