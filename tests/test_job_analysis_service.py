import json
from models.llm_response import LLMResponse
import pytest
from pydantic import ValidationError

from providers.base import LLMProvider
from services.job_analysis_service import JobAnalysisService


class MockLLMProvider(LLMProvider):

    def __init__(self, response: str):
        self.response = response
        self.call_count = 0

    def generate(
    self,
    system_prompt: str,
    user_input: str,
    response_schema: dict | None = None
    ) -> LLMResponse:

        self.call_count += 1

        return LLMResponse(
        content=self.response,
        provider="mock",
        model="test-model"
        )


def test_valid_job_analysis():

    mock_response = json.dumps({
        "role": "Backend Engineer",
        "required_skills": ["Java", "AWS"],
        "preferred_skills": ["Kafka"],
        "min_experience_years": 2,
        "summary": "Develop backend services."
    })

    provider = MockLLMProvider(mock_response)
    service = JobAnalysisService(provider)

    result = service.analyze(
        "Hiring a Backend Engineer with 2 years of experience."
    )

    assert result.role == "Backend Engineer"
    assert result.min_experience_years == 2
    assert "Java" in result.required_skills
    assert provider.call_count == 1


def test_empty_job_description():

    provider = MockLLMProvider("{}")
    service = JobAnalysisService(provider)

    with pytest.raises(ValueError):
        service.analyze("   ")

    assert provider.call_count == 0


def test_invalid_llm_response():

    provider = MockLLMProvider("Invalid JSON")
    service = JobAnalysisService(provider)

    with pytest.raises(ValidationError):
        service.analyze("Hiring a Java Developer.")