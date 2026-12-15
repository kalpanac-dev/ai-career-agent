from abc import ABC, abstractmethod


class LLMProvider(ABC):

    @abstractmethod
    def generate(
        self,
        system_prompt: str,
        user_input: str,
        response_schema: dict | None = None
    ) -> str:
        pass