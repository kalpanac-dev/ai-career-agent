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

            raise ValueError(
                "Job description cannot be empty."
            )

        logger.info("Starting job analysis")

        response = self.provider.generate(
            system_prompt=JOB_ANALYSIS_PROMPT,
            user_input=job_description,
            response_schema=JobAnalysis.model_json_schema()
        )

        result = JobAnalysis.model_validate_json(
            response.content
        )

        if response.usage is not None:

            logger.info(
                "Token usage | Input: %s | Output: %s | "
                "Thinking: %s | Total: %s",
                response.usage.input_tokens,
                response.usage.output_tokens,
                response.usage.thinking_tokens,
                response.usage.total_tokens
            )
        if response.latency_ms is not None:

            logger.info(
                "LLM latency: %.2f ms",
                response.latency_ms
            )

        if response.estimated_cost_usd is not None:

            logger.info(
                "Estimated LLM cost: $%s",
                format(response.estimated_cost_usd, ".6f")
            )

        else:

            logger.info(
                "Estimated LLM cost is unavailable"
            )
        logger.info("Job analysis completed")

        return result
