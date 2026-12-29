
import pytest

from pydantic import ValidationError

from models.token_usage import TokenUsage
from models.llm_response import LLMResponse
from models.model_pricing import ModelPricing


def test_token_usage_defaults():

    usage = TokenUsage()

    assert usage.input_tokens is None
    assert usage.output_tokens is None
    assert usage.thinking_tokens is None
    assert usage.cached_tokens is None
    assert usage.tool_tokens is None
    assert usage.total_tokens is None


def test_negative_token_count():

    with pytest.raises(ValidationError):

        TokenUsage(input_tokens=-100)


def test_negative_model_pricing():

    with pytest.raises(ValidationError):

        ModelPricing(
            input_price_per_million="-0.50",
            output_price_per_million="3.00"
        )


def test_nested_llm_response():

    usage = TokenUsage(
        input_tokens=500,
        output_tokens=100,
        total_tokens=600
    )

    response = LLMResponse(
        content="Generated response",
        provider="gemini",
        model="test-model",
        usage=usage
    )

    result = response.model_dump()

    assert result["content"] == "Generated response"
    assert result["provider"] == "gemini"
    assert result["model"] == "test-model"

    assert result["usage"]["input_tokens"] == 500
    assert result["usage"]["total_tokens"] == 600

    assert result["latency_ms"] is None
    assert result["estimated_cost_usd"] is None
