
from decimal import Decimal

from pydantic import BaseModel, Field


class ModelPricing(BaseModel):

    input_price_per_million: Decimal = Field(ge=0)

    output_price_per_million: Decimal = Field(ge=0)

    cached_input_price_per_million: Decimal | None = Field(
        default=None,
        ge=0
    )
