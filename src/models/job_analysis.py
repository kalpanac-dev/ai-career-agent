from pydantic import BaseModel, Field


class JobAnalysis(BaseModel):
    role: str
    required_skills: list[str]
    preferred_skills: list[str]
    min_experience_years: int | None = Field(ge=0)
    summary: str