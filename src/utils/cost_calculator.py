
from decimal import Decimal

from models.token_usage import TokenUsage
from models.model_pricing import ModelPricing


TOKENS_PER_MILLION = Decimal("1000000")


def calculate_cost(
    usage: TokenUsage,
    pricing: ModelPricing
) -> Decimal | None:

    if (
        usage.input_tokens is None
        or usage.output_tokens is None
        or usage.thinking_tokens is None
        or usage.cached_tokens is None
        or usage.tool_tokens is None
    ):
        return None

    if usage.tool_tokens != 0:
        return None

    if usage.cached_tokens > usage.input_tokens:
        return None

    uncached_tokens = (
        usage.input_tokens - usage.cached_tokens
    )

    billable_output_tokens = (
        usage.output_tokens + usage.thinking_tokens
    )

    input_cost = (
        Decimal(uncached_tokens)
        * pricing.input_price_per_million
        / TOKENS_PER_MILLION
    )

    output_cost = (
        Decimal(billable_output_tokens)
        * pricing.output_price_per_million
        / TOKENS_PER_MILLION
    )

    cached_cost = Decimal("0")

    if usage.cached_tokens > 0:

        if pricing.cached_input_price_per_million is None:
            return None

        cached_cost = (
            Decimal(usage.cached_tokens)
            * pricing.cached_input_price_per_million
            / TOKENS_PER_MILLION
        )

    return input_cost + output_cost + cached_cost
