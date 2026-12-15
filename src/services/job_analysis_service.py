from models.job_analysis import JobAnalysis
from prompts.job_analysis import JOB_ANALYSIS_PROMPT
from providers.base import LLMProvider


class JobAnalysisService:

    def __init__(self, provider: LLMProvider):
        self.provider = provider

    def analyze(self, job_description: str) -> JobAnalysis:

        if not job_description.strip():
            raise ValueError("Job description cannot be empty.")

        response = self.provider.generate(
            system_prompt=JOB_ANALYSIS_PROMPT,
            user_input=job_description,
            response_schema=JobAnalysis.model_json_schema()
        )

        return JobAnalysis.model_validate_json(response)