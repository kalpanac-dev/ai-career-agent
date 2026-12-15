from google import genai

from .base import LLMProvider


class GeminiProvider(LLMProvider):

    def __init__(self, api_key: str, model_name: str):
        self.client = genai.Client(api_key=api_key)
        self.model_name = model_name

    def generate(
        self,
        system_prompt: str,
        user_input: str,
        response_schema: dict | None = None
    ) -> str:

        request = {
            "model": self.model_name,
            "system_instruction": system_prompt,
            "input": user_input
        }

        if response_schema is not None:
            request["response_format"] = {
                "type": "text",
                "mime_type": "application/json",
                "schema": response_schema
            }

        interaction = self.client.interactions.create(
            **request
        )

        if not interaction.output_text:
            raise ValueError("Gemini returned an empty response.")

        return interaction.output_text