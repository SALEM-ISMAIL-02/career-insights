import json
import re
from typing import Any

from app.models.cv import CV
from app.models.jobs import JobPosting
from app.services.ollama import generate_json
from app.services.prompts import SKILL_GAP_SYSTEM

_JOB_TITLE_WORDS = re.compile(r"\b(developer|engineer|manager|senior|junior|intern)\b", re.I)

_TITLE_SKILL_PATTERNS: list[tuple[re.Pattern[str], str]] = [
    (re.compile(r"\bpython\b", re.I), "Python"),
    (re.compile(r"\btableau\b", re.I), "Tableau"),
    (re.compile(r"\bnext\.?js\b", re.I), "Next.js"),
    (re.compile(r"\breact\b", re.I), "React"),
    (re.compile(r"\bangular\b", re.I), "Angular"),
    (re.compile(r"\bruby on rails\b", re.I), "Ruby on Rails"),
    (re.compile(r"\bjava\b", re.I), "Java"),
    (re.compile(r"\bkubernetes\b", re.I), "Kubernetes"),
    (re.compile(r"\bdocker\b", re.I), "Docker"),
    (re.compile(r"\baws\b", re.I), "AWS"),
]


def _compact_jobs(jobs: list[JobPosting]) -> str:
    rows = [
        {
            "title": job.title,
            "company": job.company,
            "location": job.location,
            "is_remote": job.is_remote,
            "url": job.job_url,
        }
        for job in jobs
    ]
    return json.dumps(rows, ensure_ascii=False, indent=2)


def _compact_cv(cv: CV) -> str:
    payload = {
        "name": cv.basics.name,
        "location": cv.basics.location,
        "summary": cv.basics.summary,
        "skills": cv.skills,
        "work": [
            {
                "company": w.company,
                "position": w.position,
                "startDate": w.startDate,
                "endDate": w.endDate,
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
        "projects": cv.projects,
    }
    return json.dumps(payload, ensure_ascii=False, indent=2)


def _extract_missing_skills(raw: Any) -> list[str]:
    if isinstance(raw, list):
        return _dedupe_skills(str(skill).strip() for skill in raw if str(skill).strip())

    if isinstance(raw, dict):
        if "missing_skills" in raw and isinstance(raw["missing_skills"], list):
            return _dedupe_skills(
                str(skill).strip() for skill in raw["missing_skills"] if str(skill).strip()
            )

        for key in ("skill_gaps", "recommended_focus"):
            value = raw.get(key)
            if isinstance(value, list) and value:
                if key == "skill_gaps" and isinstance(value[0], dict):
                    return _dedupe_skills(
                        str(item.get("skill", "")).strip()
                        for item in value
                        if item.get("skill")
                    )
                return _dedupe_skills(str(skill).strip() for skill in value if str(skill).strip())

        # Fallback when the model returns {"Python": "", "Tableau": ""}
        if all(isinstance(v, str) for v in raw.values()):
            return _dedupe_skills(key.strip() for key in raw if key.strip())

    return []


def _is_valid_skill_name(skill: str) -> bool:
    cleaned = skill.strip()
    if not cleaned or len(cleaned) > 40:
        return False
    return _JOB_TITLE_WORDS.search(cleaned) is None


def _normalize_skill_name(skill: str) -> str:
    return skill.strip().casefold().replace(".", "").replace(" ", "")


def _cv_skill_set(cv: CV) -> set[str]:
    return {_normalize_skill_name(skill) for skill in cv.skills if skill.strip()}


def _title_based_gaps(jobs: list[JobPosting], cv: CV) -> list[str]:
    cv_skills = _cv_skill_set(cv)
    found: list[str] = []

    for job in jobs:
        haystack = f"{job.title} {job.company}"
        for pattern, skill_name in _TITLE_SKILL_PATTERNS:
            if pattern.search(haystack) and _normalize_skill_name(skill_name) not in cv_skills:
                found.append(skill_name)

    return _dedupe_skills(found)


def _merge_skill_lists(*lists: list[str]) -> list[str]:
    merged: list[str] = []
    for items in lists:
        merged.extend(items)
    return _dedupe_skills(merged)


def _dedupe_skills(skills) -> list[str]:
    seen: set[str] = set()
    result: list[str] = []
    for skill in skills:
        key = skill.casefold()
        if key not in seen:
            seen.add(key)
            result.append(skill)
    return result


async def analyze_skill_gap(jobs: list[JobPosting], cv: CV) -> list[str]:
    user_prompt = (
        "List missing skills between this CV and these target jobs.\n"
        "Only treat a skill as present if it appears in the CV skills list "
        "(ignore certificates and education unless the skill is in skills).\n\n"
        f"JOBS:\n{_compact_jobs(jobs)}\n\n"
        f"CV:\n{_compact_cv(cv)}"
    )
    raw = await generate_json(SKILL_GAP_SYSTEM, user_prompt)
    model_gaps = _extract_missing_skills(raw)
    title_gaps = _title_based_gaps(jobs, cv)
    merged = _merge_skill_lists(title_gaps, model_gaps)
    cv_skills = _cv_skill_set(cv)
    return [
        skill
        for skill in merged
        if _is_valid_skill_name(skill)
        and _normalize_skill_name(skill) not in cv_skills
        and not any(
            _normalize_skill_name(skill) in cv_skill or cv_skill in _normalize_skill_name(skill)
            for cv_skill in cv_skills
        )
    ]
