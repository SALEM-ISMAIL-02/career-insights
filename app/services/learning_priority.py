import json

from app.models.cv import CV
from app.models.jobs import JobPosting
from app.services.ollama import generate_json
from app.services.prompts import LEARNING_PRIORITY_SYSTEM


async def build_learning_priority(
    skill_gap: list[str] | dict,
    cv: CV,
    jobs: list[JobPosting],
) -> dict:
    jobs_blob = json.dumps(
        [{"title": j.title, "company": j.company} for j in jobs],
        ensure_ascii=False,
        indent=2,
    )
    cv_blob = json.dumps(
        {
            "name": cv.basics.name,
            "skills": cv.skills,
            "work": [{"company": w.company, "position": w.position} for w in cv.work],
            "education": [e.degree for e in cv.education],
        },
        ensure_ascii=False,
        indent=2,
    )
    if isinstance(skill_gap, list):
        gap_blob = json.dumps({"missing_skills": skill_gap}, ensure_ascii=False, indent=2)
    else:
        gap_blob = json.dumps(skill_gap, ensure_ascii=False, indent=2)

    user_prompt = (
        "Create a prioritized learning plan from this skill gap analysis.\n\n"
        f"SKILL GAP:\n{gap_blob}\n\n"
        f"CV:\n{cv_blob}\n\n"
        f"TARGET JOBS:\n{jobs_blob}"
    )
    return await generate_json(LEARNING_PRIORITY_SYSTEM, user_prompt, max_tokens=2048)
