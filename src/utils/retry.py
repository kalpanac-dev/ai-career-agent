
import time
import random
import logging

from typing import Callable, TypeVar
from exceptions.llm_errors import RetryableLLMError


logger = logging.getLogger(__name__)

T = TypeVar("T")


def execute_with_retry(
    operation: Callable[[], T],
    max_attempts: int = 3,
    base_delay: float = 1.0,
    max_delay: float = 10.0
) -> T:

    if max_attempts < 1:
        raise ValueError("max_attempts must be at least 1.")

    if base_delay < 0 or max_delay < 0:
        raise ValueError("Delays cannot be negative.")

    for attempt in range(max_attempts):

        try:
            logger.debug(
                "Executing attempt %d/%d",
                attempt + 1,
                max_attempts
            )

            return operation()

        except RetryableLLMError as error:

            if attempt == max_attempts - 1:
                logger.error(
                    "All %d attempts exhausted",
                    max_attempts
                )
                raise

            exponential_delay = min(
                max_delay,
                base_delay * (2 ** attempt)
            )

            delay = random.uniform(
                0,
                exponential_delay
            )

            logger.warning(
                "Attempt %d/%d failed (%s). "
                "Retrying in %.2f seconds",
                attempt + 1,
                max_attempts,
                type(error).__name__,
                delay
            )

            time.sleep(delay)
