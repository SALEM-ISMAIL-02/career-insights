from fastapi import APIRouter, HTTPException

from app.models.cv import CV
from app.models.requests import PersonalizedDigestRequest
from app.services.ollama import OllamaError
from app.services.personalized_digest import generate_personalized_digest

router = APIRouter(prefix="/personalized-digest", tags=["Career Insights"])


@router.post("")
async def personalized_digest(cv: CV):
    """Generate a concise career briefing summary based on the user's CV.
    
    The request body should be the CV object (matching the cv.py model).
    Returns: {"summary": "..."}
    """
    try:
        return await generate_personalized_digest(cv)
    except OllamaError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
