
from decimal import Decimal

import pytest

from models.token_usage import TokenUsage
from models.model_pricing import ModelPricing
from utils.cost_calculator import calculate_cost


@pytest.fixture
def pricing():

    return ModelPricing(
        input_price_per_million=Decimal("0.50"),
        output_price_per_million=Decimal("3.00"),
        cached_input_price_per_million=Decimal("0.10")
    )


@pytest.fixture
def usage():

    return TokenUsage(
        input_tokens=600,
        output_tokens=150,
        thinking_tokens=50,
        cached_tokens=0,
        tool_tokens=0,
        total_tokens=800
    )


def test_cost_without_caching(usage, pricing):

    cost = calculate_cost(usage, pricing)

    assert cost == Decimal("0.000900")


def test_cost_with_caching(usage, pricing):

    usage.cached_tokens = 200

    cost = calculate_cost(usage, pricing)

    assert cost == Decimal("0.000820")


def test_thinking_token_cost(usage, pricing):

    usage.thinking_tokens = 100

    cost = calculate_cost(usage, pricing)

    assert cost == Decimal("0.001050")


def test_zero_tokens(pricing):

    usage = TokenUsage(
        input_tokens=0,
        output_tokens=0,
        thinking_tokens=0,
        cached_tokens=0,
        tool_tokens=0,
        total_tokens=0
    )

    cost = calculate_cost(usage, pricing)

    assert cost == Decimal("0")


def test_missing_metadata(usage, pricing):

    usage.input_tokens = None

    cost = calculate_cost(usage, pricing)

    assert cost is None


def test_missing_cached_pricing(usage, pricing):

    usage.cached_tokens = 200

    pricing.cached_input_price_per_million = None

    cost = calculate_cost(usage, pricing)

    assert cost is None


def test_invalid_cached_tokens(usage, pricing):

    usage.cached_tokens = 700

    cost = calculate_cost(usage, pricing)

    assert cost is None


def test_unsupported_tool_tokens(usage, pricing):

    usage.tool_tokens = 100

    cost = calculate_cost(usage, pricing)

    assert cost is None
