
from pydantic import BaseModel, Field


class TokenUsage(BaseModel):

    input_tokens: int | None = Field(default=None, ge=0)

    output_tokens: int | None = Field(default=None, ge=0)

    thinking_tokens: int | None = Field(default=None, ge=0)

    cached_tokens: int | None = Field(default=None, ge=0)

    tool_tokens: int | None = Field(default=None, ge=0)

    total_tokens: int | None = Field(default=None, ge=0)
