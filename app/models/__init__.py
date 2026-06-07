from app.models.cv import CV
from app.models.jobs import JobPosting
from app.models.requests import (
    LearningPriorityRequest,
    PersonalizedDigestRequest,
    SkillGapRequest,
)

__all__ = [
    "CV",
    "JobPosting",
    "SkillGapRequest",
    "LearningPriorityRequest",
    "PersonalizedDigestRequest",
]
