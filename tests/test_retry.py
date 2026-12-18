
import pytest

from unittest.mock import Mock, patch

from utils.retry import execute_with_retry

from exceptions.llm_errors import (
    RetryableLLMError,
    NonRetryableLLMError
)


def test_immediate_success():

    operation = Mock(return_value="Success")

    result = execute_with_retry(operation)

    assert result == "Success"
    operation.assert_called_once()


def test_retry_then_success():

    operation = Mock(
        side_effect=[
            RetryableLLMError("503"),
            RetryableLLMError("503"),
            "Success"
        ]
    )

    with patch("utils.retry.time.sleep") as mock_sleep:

        result = execute_with_retry(operation)

        assert result == "Success"
        assert operation.call_count == 3
        assert mock_sleep.call_count == 2


def test_max_attempts_exhausted():

    operation = Mock(
        side_effect=RetryableLLMError("503")
    )

    with patch("utils.retry.time.sleep") as mock_sleep:

        with pytest.raises(RetryableLLMError):
            execute_with_retry(
                operation,
                max_attempts=3
            )

        assert operation.call_count == 3
        assert mock_sleep.call_count == 2


def test_non_retryable_error():

    operation = Mock(
        side_effect=NonRetryableLLMError("401")
    )

    with patch("utils.retry.time.sleep") as mock_sleep:

        with pytest.raises(NonRetryableLLMError):
            execute_with_retry(operation)

        operation.assert_called_once()
        mock_sleep.assert_not_called()


def test_invalid_max_attempts():

    operation = Mock()

    with pytest.raises(ValueError):
        execute_with_retry(
            operation,
            max_attempts=0
        )

    operation.assert_not_called()


def test_negative_delay():

    operation = Mock()

    with pytest.raises(ValueError):
        execute_with_retry(
            operation,
            base_delay=-1
        )

    operation.assert_not_called()


def test_exponential_backoff():

    operation = Mock(
        side_effect=[
            RetryableLLMError("503"),
            RetryableLLMError("503"),
            RetryableLLMError("503"),
            "Success"
        ]
    )

    with patch("utils.retry.time.sleep") as mock_sleep:

        with patch(
            "utils.retry.random.uniform",
            side_effect=lambda low, high: high
        ) as mock_random:

            result = execute_with_retry(
                operation,
                max_attempts=4,
                base_delay=1,
                max_delay=3
            )

            assert result == "Success"

            delays = [
                call.args[0]
                for call in mock_sleep.call_args_list
            ]

            assert delays == [1, 2, 3]
            assert mock_random.call_count == 3
