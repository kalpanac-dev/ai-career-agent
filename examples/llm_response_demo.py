
import sys

sys.path.insert(0, "src")

from models.token_usage import TokenUsage
from models.llm_response import LLMResponse


usage = TokenUsage(
    input_tokens=320,
    output_tokens=85,
    thinking_tokens=120,
    cached_tokens=0,
    tool_tokens=0,
    total_tokens=525
)

response = LLMResponse(
    content="Generated job analysis",
    provider="gemini",
    model="example-model",
    usage=usage
)

print(response.model_dump_json(indent=2))

print("\nIndividual properties:")

print(response.provider)
print(response.model)
print(response.usage.input_tokens)
print(response.usage.total_tokens)
