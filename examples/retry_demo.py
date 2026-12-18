import sys

sys.path.insert(0, "src")

from utils.retry import execute_with_retry
from exceptions.llm_errors import RetryableLLMError


attempt_count = 0


def simulate_api_call():

    global attempt_count

    attempt_count += 1

    print(f"API attempt: {attempt_count}")

    if attempt_count < 3:
        raise RetryableLLMError(
            "503 Service Unavailable"
        )

    return "API request successful"


result = execute_with_retry(simulate_api_call)

print(result)