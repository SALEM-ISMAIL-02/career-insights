from typing import Any, Optional

from pydantic import BaseModel, Field


class CVBasics(BaseModel):
    name: Optional[str] = None
    label: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    image: Optional[str] = None
    summary: Optional[str] = None
    location: Optional[str] = None
    url: Optional[str] = None
    profiles: list[dict[str, Any]] = Field(default_factory=list)


class CVWork(BaseModel):
    company: Optional[str] = None
    position: Optional[str] = None
    location: Optional[str] = None
    startDate: Optional[str] = None
    endDate: Optional[str] = None
    current: bool = False
    summary: Optional[str] = None
    highlights: list[str] = Field(default_factory=list)


class CVEducation(BaseModel):
    institution: Optional[str] = None
    degree: Optional[str] = None
    field: Optional[str] = None
    startDate: Optional[str] = None
    endDate: Optional[str] = None
    score: Optional[str] = None
    summary: Optional[str] = None
    highlights: list[str] = Field(default_factory=list)


class CVLanguage(BaseModel):
    language: str
    fluency: Optional[str] = None


class CVCertificate(BaseModel):
    name: str
    issuer: Optional[str] = None
    date: Optional[str] = None
    url: Optional[str] = None


class CV(BaseModel):
    schema_url: Optional[str] = Field(default=None, alias="$schema")
    basics: CVBasics
    work: list[CVWork] = Field(default_factory=list)
    education: list[CVEducation] = Field(default_factory=list)
    skills: list[str] = Field(default_factory=list)
    languages: list[CVLanguage] = Field(default_factory=list)
    projects: list[dict[str, Any]] = Field(default_factory=list)
    certificates: list[CVCertificate] = Field(default_factory=list)
    references: list[dict[str, Any]] = Field(default_factory=list)
    referencesMode: Optional[str] = None
    publications: list[dict[str, Any]] = Field(default_factory=list)
    awards: list[dict[str, Any]] = Field(default_factory=list)
    interests: list[str] = Field(default_factory=list)
    volunteer: list[dict[str, Any]] = Field(default_factory=list)
    meta: Optional[dict[str, Any]] = None

    model_config = {"populate_by_name": True}
