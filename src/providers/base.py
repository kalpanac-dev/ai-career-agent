
from abc import ABC, abstractmethod

from models.llm_response import LLMResponse


class LLMProvider(ABC):

    @abstractmethod
    def generate(
        self,
        system_prompt: str,
        user_input: str,
        response_schema: dict | None = None
    ) -> LLMResponse:

        pass
