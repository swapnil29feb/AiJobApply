from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class JobMatchBase(BaseModel):
    user_id: int
    job_id: int
    match_score: float = Field(ge=0, le=100)
    matched_skills: list[str]
    missing_skills: list[str]
    recommendation_reason: Optional[str] = None


class JobMatchCreate(JobMatchBase):
    pass


class JobMatchResponse(JobMatchBase):
    id: int

    created_at: datetime

    class Config:
        from_attributes = True