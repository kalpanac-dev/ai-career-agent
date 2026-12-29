
from decimal import Decimal

from pydantic import BaseModel, Field

from models.token_usage import TokenUsage


class LLMResponse(BaseModel):

    content: str

    provider: str

    model: str

    usage: TokenUsage | None = None

    latency_ms: float | None = Field(
        default=None,
        ge=0
    )

    estimated_cost_usd: Decimal | None = Field(
        default=None,
        ge=0
    )
