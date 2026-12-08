import json

from src.models.job_analysis import JobAnalysis



job = JobAnalysis(
    role="Backend Software Engineer",
    required_skills=["Java", "Spring Boot", "AWS"],
    preferred_skills=["Kafka"],
    min_experience_years=2,
    summary="Develop and maintain backend services."
)
job_dict = job.model_dump()

print(job_dict)
print(type(job_dict))

schema = JobAnalysis.model_json_schema()

print(json.dumps(schema, indent=2))

from pydantic import ValidationError

try:
    invalid_job = JobAnalysis(
        role="Backend Engineer",
        required_skills=["Java", "AWS"],
        preferred_skills=["Kafka"],
        min_experience_years=-5,
        summary="Develop backend services."
    )

except ValidationError as error:
    print(error)