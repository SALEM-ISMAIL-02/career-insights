import json

from app.models.cv import CV
from app.services.ollama import generate_json
from app.services.prompts import PERSONALIZED_DIGEST_SYSTEM


async def generate_personalized_digest(cv: CV, max_items: int = 5) -> dict:
    cv_blob = json.dumps(
        {
            "name": cv.basics.name,
            "location": cv.basics.location,
            "label": cv.basics.label,
            "summary": cv.basics.summary,
            "skills": cv.skills,
            "work": [
                {
                    "company": w.company,
                    "position": w.position,
                    "highlights": w.highlights,
                }
                for w in cv.work
            ],
            "education": [
                {
                    "institution": e.institution,
                    "degree": e.degree,
                    "field": e.field,
                }
                for e in cv.education
            ],
            "certificates": [c.name for c in cv.certificates],
            "languages": [lang.language for lang in cv.languages],
            "interests": cv.interests,
        },
        ensure_ascii=False,
        indent=2,
    )

    user_prompt = (
        f"Generate a concise career briefing for this candidate.\n\n"
        f"CV:\n{cv_blob}"
    )
    return await generate_json(PERSONALIZED_DIGEST_SYSTEM, user_prompt, max_tokens=512)
