
import pytest

from unittest.mock import Mock, patch
from google.genai import errors

from providers.gemini_provider import GeminiProvider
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

    provider.client.interactions.create.return_value = Mock(
        output_text="Success"
    )

    result = provider.generate("System prompt", "User input")

    assert result == "Success"

    provider.client.interactions.create.assert_called_once()


def test_retryable_api_error(provider):

    provider.client.interactions.create.side_effect = [
        errors.ServerError(503, {"error": {
            "message": "Service unavailable"
        }}),
        Mock(output_text="Success")
    ]

    with patch("utils.retry.time.sleep") as mock_sleep:

        result = provider.generate(
            "System prompt",
            "User input"
        )

        assert result == "Success"
        assert provider.client.interactions.create.call_count == 2
        mock_sleep.assert_called_once()


def test_non_retryable_api_error(provider):

    provider.client.interactions.create.side_effect = (
        errors.ClientError(401, {"error": {
            "message": "Unauthorized"
        }})
    )

    with patch("utils.retry.time.sleep") as mock_sleep:

        with pytest.raises(NonRetryableLLMError):
            provider.generate("System prompt", "User input")

        provider.client.interactions.create.assert_called_once()
        mock_sleep.assert_not_called()


def test_empty_response(provider):

    provider.client.interactions.create.return_value = Mock(
        output_text=""
    )

    with pytest.raises(NonRetryableLLMError):
        provider.generate("System prompt", "User input")

    provider.client.interactions.create.assert_called_once()


def test_retry_exhaustion(provider):

    provider.client.interactions.create.side_effect = (
        errors.ServerError(503, {"error": {
            "message": "Service unavailable"
        }})
    )

    with patch("utils.retry.time.sleep") as mock_sleep:

        with pytest.raises(RetryableLLMError):
            provider.generate("System prompt", "User input")

        assert provider.client.interactions.create.call_count == 3
        assert mock_sleep.call_count == 2
