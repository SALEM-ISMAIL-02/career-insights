from typing import Optional

from fastapi import APIRouter, File, Form, HTTPException, UploadFile

from app.models.requests import SkillGapRequest
from app.services.ollama import OllamaError
from app.services.parsers import parse_cv_json, parse_jobs_json, read_upload_json
from app.services.skill_gap import analyze_skill_gap

router = APIRouter(prefix="/skill-gap", tags=["Career Insights"])


 

@router.post("/form", response_model=list[str])
async def skill_gap_form(
    jobs: Optional[str] = Form(
        None,
        description="Raw JSON array of job postings from your jobs API.",
    ),
    cv: Optional[str] = Form(
        None,
        description="Raw JSON CV object from your CV API.",
    ),
    jobs_file: Optional[UploadFile] = File(
        None,
        description="Alternatively, upload the jobs JSON array file.",
    ),
    cv_file: Optional[UploadFile] = File(
        None,
        description="Alternatively, upload the CV JSON object file.",
    ),
):
    """Same as POST /skill-gap but accepts multipart form fields for Swagger UI."""
    jobs_raw = jobs
    cv_raw = cv

    if jobs_file is not None:
        jobs_raw = await read_upload_json(jobs_file)
    if cv_file is not None:
        cv_raw = await read_upload_json(cv_file)

    if not jobs_raw:
        raise HTTPException(
            status_code=422,
            detail="Missing jobs input. Provide the `jobs` form field or upload `jobs_file`.",
        )
    if not cv_raw:
        raise HTTPException(
            status_code=422,
            detail="Missing cv input. Provide the `cv` form field or upload `cv_file`.",
        )

    job_list = parse_jobs_json(jobs_raw)
    cv_data = parse_cv_json(cv_raw)

    try:
        return await analyze_skill_gap(job_list, cv_data)
    except OllamaError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
