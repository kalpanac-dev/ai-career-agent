import logging

from models.job_analysis import JobAnalysis
from prompts.job_analysis import JOB_ANALYSIS_PROMPT
from providers.base import LLMProvider


logger = logging.getLogger(__name__)


class JobAnalysisService:

    def __init__(self, provider: LLMProvider):
        self.provider = provider

    def analyze(self, job_description: str) -> JobAnalysis:

        if not job_description.strip():
            logger.warning("Empty job description received")
            raise ValueError("Job description cannot be empty.")

        logger.info("Starting job analysis")

        response = self.provider.generate(
            system_prompt=JOB_ANALYSIS_PROMPT,
            user_input=job_description,
            response_schema=JobAnalysis.model_json_schema()
        )

        result = JobAnalysis.model_validate_json(response)

        logger.info("Job analysis completed")

        return result