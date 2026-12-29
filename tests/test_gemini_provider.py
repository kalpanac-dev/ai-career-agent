
import pytest

from unittest.mock import patch
from types import SimpleNamespace
from google.genai import errors
from decimal import Decimal
from models.model_pricing import ModelPricing
from providers.gemini_provider import GeminiProvider
from models.llm_response import LLMResponse
from exceptions.llm_errors import (
    NonRetryableLLMError,
    RetryableLLMError
)


@pytest.fixture
def provider():

    with patch("providers.gemini_provider.genai.Client"):
        yield GeminiProvider(
            api_key="test-key",
            model_name="test-model"
        )


def test_successful_response(provider):

    provider.client.interactions.create.return_value = (
        SimpleNamespace(
            output_text="Success",
            usage=None
        )
    )

    result = provider.generate(
        "System prompt",
        "User input"
    )

    assert isinstance(result, LLMResponse)
    assert result.content == "Success"
    assert result.provider == "gemini"
    assert result.model == "test-model"
    assert result.usage is None

    provider.client.interactions.create.assert_called_once()


def test_retryable_api_error(provider):

    provider.client.interactions.create.side_effect = [
        errors.ServerError(
            503,
            {"error": {
                "message": "Service unavailable"
            }}
        ),
        SimpleNamespace(
            output_text="Success",
            usage=None
        )
    ]

    with patch("utils.retry.time.sleep") as mock_sleep:

        result = provider.generate(
            "System prompt",
            "User input"
        )

        assert isinstance(result, LLMResponse)
        assert result.content == "Success"
        assert result.provider == "gemini"
        assert result.model == "test-model"
        assert result.usage is None

        assert provider.client.interactions.create.call_count == 2

        mock_sleep.assert_called_once()


def test_non_retryable_api_error(provider):

    provider.client.interactions.create.side_effect = (
        errors.ClientError(
            401,
            {"error": {
                "message": "Unauthorized"
            }}
        )
    )

    with patch("utils.retry.time.sleep") as mock_sleep:

        with pytest.raises(NonRetryableLLMError):

            provider.generate(
                "System prompt",
                "User input"
            )

        provider.client.interactions.create.assert_called_once()

        mock_sleep.assert_not_called()


def test_empty_response(provider):

    provider.client.interactions.create.return_value = (
        SimpleNamespace(
            output_text="",
            usage=None
        )
    )

    with pytest.raises(NonRetryableLLMError):

        provider.generate(
            "System prompt",
            "User input"
        )

    provider.client.interactions.create.assert_called_once()


def test_retry_exhaustion(provider):

    provider.client.interactions.create.side_effect = (
        errors.ServerError(
            503,
            {"error": {
                "message": "Service unavailable"
            }}
        )
    )

    with patch("utils.retry.time.sleep") as mock_sleep:

        with pytest.raises(RetryableLLMError):

            provider.generate(
                "System prompt",
                "User input"
            )

        assert provider.client.interactions.create.call_count == 3
        assert mock_sleep.call_count == 2


def test_usage_metadata_extraction(provider):

    provider.client.interactions.create.return_value = (
        SimpleNamespace(
            output_text="Success",
            usage=SimpleNamespace(
                total_input_tokens=600,
                total_output_tokens=150,
                total_thought_tokens=50,
                total_cached_tokens=200,
                total_tool_use_tokens=0,
                total_tokens=800
            )
        )
    )

    result = provider.generate(
        "System prompt",
        "User input"
    )

    assert result.usage is not None

    assert result.usage.input_tokens == 600
    assert result.usage.output_tokens == 150
    assert result.usage.thinking_tokens == 50
    assert result.usage.cached_tokens == 200
    assert result.usage.tool_tokens == 0
    assert result.usage.total_tokens == 800


def test_partial_usage_metadata(provider):

    provider.client.interactions.create.return_value = (
        SimpleNamespace(
            output_text="Success",
            usage=SimpleNamespace(
                total_input_tokens=500
            )
        )
    )

    result = provider.generate(
        "System prompt",
        "User input"
    )

    assert result.usage.input_tokens == 500
    assert result.usage.output_tokens is None
    assert result.usage.thinking_tokens is None
    assert result.usage.cached_tokens is None
    assert result.usage.tool_tokens is None
    assert result.usage.total_tokens is None


def test_latency_measurement(provider):

    provider.client.interactions.create.return_value = (
        SimpleNamespace(
            output_text="Success",
            usage=None
        )
    )

    with patch(
        "providers.gemini_provider.time.perf_counter",
        side_effect=[10.0, 12.5]
    ):

        result = provider.generate(
            "System prompt",
            "User input"
        )

    assert result.latency_ms == pytest.approx(2500.0)


def test_estimated_cost(provider):

    provider.pricing = ModelPricing(
        input_price_per_million=Decimal("0.50"),
        output_price_per_million=Decimal("3.00"),
        cached_input_price_per_million=Decimal("0.10")
    )

    provider.client.interactions.create.return_value = (
        SimpleNamespace(
            output_text="Success",
            usage=SimpleNamespace(
                total_input_tokens=600,
                total_output_tokens=150,
                total_thought_tokens=50,
                total_cached_tokens=200,
                total_tool_use_tokens=0,
                total_tokens=800
            )
        )
    )

    result = provider.generate(
        "System prompt",
        "User input"
    )

    assert result.estimated_cost_usd == Decimal(
        "0.000820"
    )


def test_cost_without_pricing(provider):

    provider.client.interactions.create.return_value = (
        SimpleNamespace(
            output_text="Success",
            usage=SimpleNamespace(
                total_input_tokens=600,
                total_output_tokens=150,
                total_thought_tokens=50,
                total_cached_tokens=0,
                total_tool_use_tokens=0,
                total_tokens=800
            )
        )
    )

    result = provider.generate(
        "System prompt",
        "User input"
    )

    assert result.usage is not None
    assert result.estimated_cost_usd is None
