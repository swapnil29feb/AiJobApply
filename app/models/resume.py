from pydantic import BaseModel, EmailStr
from datetime import datetime


class ResumeBase(BaseModel):
    id: int
    user_id: int
    original_resume_path: str
    tailored_resume_path: str
    parsed_resume_skills: list[str]
    experience_years: int
    created_at: datetime