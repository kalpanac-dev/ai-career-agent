
from google import genai
from google.genai import errors
from google.genai import types
import logging
from .base import LLMProvider
import time
from models.token_usage import TokenUsage
from models.llm_response import LLMResponse
from models.model_pricing import ModelPricing
from utils.cost_calculator import calculate_cost
from exceptions.llm_errors import (
    RetryableLLMError,
    NonRetryableLLMError
)
from utils.retry import execute_with_retry


logger = logging.getLogger(__name__)
class GeminiProvider(LLMProvider):

    def __init__(self, api_key: str, model_name: str, pricing: ModelPricing | None = None):
        self.client = genai.Client(
            api_key=api_key,
            http_options=types.HttpOptions(
                retry_options=types.HttpRetryOptions(
                    attempts=1
                )
            )
        )
        self.model_name = model_name
        self.pricing = pricing
    def generate(
        self,
        system_prompt: str,
        user_input: str,
        response_schema: dict | None = None
    ) -> LLMResponse:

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

        start_time = time.perf_counter()

        response = execute_with_retry(
            lambda: self._execute_request(request)
        )

        response.latency_ms = (
            time.perf_counter() - start_time
        ) * 1000
        if (
            response.usage is not None
            and self.pricing is not None
        ):
            response.estimated_cost_usd = calculate_cost(
                response.usage,
                self.pricing
            )
        return response

    def _extract_usage(
        self,
        interaction
    ) -> TokenUsage | None:

        usage = getattr(interaction, "usage", None)

        if usage is None:
            return None

        return TokenUsage(
            input_tokens=getattr(
                usage, "total_input_tokens", None
            ),
            output_tokens=getattr(
                usage, "total_output_tokens", None
            ),
            thinking_tokens=getattr(
                usage, "total_thought_tokens", None
            ),
            cached_tokens=getattr(
                usage, "total_cached_tokens", None
            ),
            tool_tokens=getattr(
                usage, "total_tool_use_tokens", None
            ),
            total_tokens=getattr(
                usage, "total_tokens", None
            )
        )

    def _execute_request(self, request: dict) -> LLMResponse:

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

        usage = self._extract_usage(interaction)

        return LLMResponse(
            content=interaction.output_text,
            provider="gemini",
            model=self.model_name,
            usage=usage
        )
