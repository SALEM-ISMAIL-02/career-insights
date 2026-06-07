import json
from typing import Any

from fastapi import HTTPException

from app.models.cv import CV
from app.models.jobs import JobPosting


def parse_jobs_json(raw: str) -> list[JobPosting]:
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise HTTPException(
            status_code=422,
            detail=f"Invalid JSON in jobs input: {exc.msg}",
        ) from exc

    if not isinstance(data, list):
        raise HTTPException(status_code=422, detail="jobs must be a JSON array")

    if not data:
        raise HTTPException(status_code=422, detail="jobs array must not be empty")

    try:
        return [JobPosting(**item) for item in data]
    except (TypeError, ValueError) as exc:
        raise HTTPException(status_code=422, detail=f"Invalid job object: {exc}") from exc


def parse_cv_json(raw: str) -> CV:
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise HTTPException(
            status_code=422,
            detail=f"Invalid JSON in cv input: {exc.msg}",
        ) from exc

    if not isinstance(data, dict):
        raise HTTPException(status_code=422, detail="cv must be a JSON object")

    try:
        return CV(**data)
    except (TypeError, ValueError) as exc:
        raise HTTPException(status_code=422, detail=f"Invalid CV object: {exc}") from exc


async def read_upload_json(upload: Any) -> str:
    content = await upload.read()
    try:
        return content.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise HTTPException(status_code=422, detail="Uploaded file must be UTF-8 JSON") from exc
