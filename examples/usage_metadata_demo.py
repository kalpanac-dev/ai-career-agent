import sys

sys.path.insert(0, "src")

from google import genai
from config.settings import settings
from models.job_analysis import JobAnalysis
from prompts.job_analysis import JOB_ANALYSIS_PROMPT


client = genai.Client(
    api_key=settings.GEMINI_API_KEY
)

job_description = """
Hiring a Backend Software Engineer with
3 years of experience in Java, Spring Boot,
REST APIs and AWS. Experience with Kafka
and Docker is preferred.
"""

interaction = client.interactions.create(
    model=settings.GEMINI_MODEL,
    system_instruction=JOB_ANALYSIS_PROMPT,
    input=job_description,
    response_format={
        "type": "text",
        "mime_type": "application/json",
        "schema": JobAnalysis.model_json_schema()
    }
)

usage = interaction.usage

if usage is not None:

    print("\nToken Usage Report")
    print("-" * 40)

    print(f"Input tokens: {usage.total_input_tokens}")
    print(f"Output tokens: {usage.total_output_tokens}")
    print(f"Thinking tokens: {usage.total_thought_tokens}")
    print(f"Cached tokens: {usage.total_cached_tokens}")
    print(f"Tool tokens: {usage.total_tool_use_tokens}")
    print(f"Total tokens: {usage.total_tokens}")

else:
    print("Usage metadata is unavailable.")