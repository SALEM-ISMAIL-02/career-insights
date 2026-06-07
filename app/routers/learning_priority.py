from fastapi import APIRouter, HTTPException

from app.models.cv import CV
from app.models.jobs import JobPosting
from app.models.requests import LearningPriorityRequest
from app.services.learning_priority import build_learning_priority
from app.services.ollama import OllamaError

router = APIRouter(prefix="/learning-priority", tags=["Career Insights"])


@router.post("")
async def learning_priority(
    skill_gap: LearningPriorityRequest,
):
    """Prioritize skills to learn and suggest projects to strengthen the CV.
    
    Send the missing skills array as the request body (the output from skill-gap API).
    Body: ["Next.js", "React", "Ruby on Rails", "Tableau"]
    """
    try:
        return await build_learning_priority(skill_gap, CV(basics={}), [])
    except OllamaError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
