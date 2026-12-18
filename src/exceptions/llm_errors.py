class LLMProviderError(Exception):
    """Base exception for LLM provider failures."""
    pass


class RetryableLLMError(LLMProviderError):
    """Temporary failure that may succeed on retry."""
    pass


class NonRetryableLLMError(LLMProviderError):
    """Failure that should not be automatically retried."""
    pass