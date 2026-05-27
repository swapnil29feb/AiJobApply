from datetime import date
from enum import Enum
from typing import Optional
from pydantic import BaseModel, Field, HttpUrl


class JobPortal(str, Enum):
    LINKEDIN = "linkedin"
    NAUKRI = "naukri"
    FOUNDIT = "foundit"
    INDEED = "indeed"
    
    
# Base fields shared by all Job schemas
class JobBase(BaseModel):
    portal_name: JobPortal
    external_job_id: str
    title: str = Field(min_length=3, max_length=255)
    company: str = Field(min_length=2, max_length=255)
    location: str = Field(min_length=2, max_length=255)
    salary_min: Optional[int] = None
    salary_max: Optional[int] = None
    currency: Optional[str] = None
    skills_required: list[str]
    job_url: HttpUrl = Field(min_length=1, max_length=255, regex=r'^https?://')
    description: str = Field(min_length=10)
    posted_date: date

# Schema for creating a job (Request)
class JobCreate(JobBase):
    pass

# Schema for reading a job (Response includes the auto-generated database ID)
class JobResponse(JobBase):
    id: int

    class Config:
        from_attributes = True  # Allows Pydantic to read ORM data
