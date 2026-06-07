from typing import Any

from pydantic import BaseModel, Field

from app.models.cv import CV
from app.models.jobs import JobPosting


class SkillGapRequest(BaseModel):
    jobs: list[JobPosting] = Field(
        ...,
        min_length=1,
        description="Job postings array exactly as received from your jobs API",
    )
    cv: CV = Field(..., description="CV object exactly as received from your CV API")


# LearningPriorityRequest now accepts just the skill gap output (list of missing skills)
LearningPriorityRequest = list[str]


class PersonalizedDigestRequest(BaseModel):
    cv: CV
    max_items: int = Field(default=5, ge=1, le=10)
