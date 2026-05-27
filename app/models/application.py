from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class Application(BaseModel):
    id: int
    user_id: int
    job_id: int
    applied_at: datetime    
    resume_id: int
    status: str = Field(default="applied", regex="^(applied|interviewing|offered|rejected)$")
    feedback: Optional[str] = None

    class Config:
        from_attributes = True  # Allows Pydantic to read ORM data 