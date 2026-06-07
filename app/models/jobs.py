from typing import Optional

from pydantic import BaseModel, Field


class JobPosting(BaseModel):
    id: str
    site: str
    title: str
    company: str
    location: str
    date_posted: int
    job_url: str
    is_remote: bool = False
    min_amount: Optional[float] = None
    max_amount: Optional[float] = None
    currency: Optional[str] = None
