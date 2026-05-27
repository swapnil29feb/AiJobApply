from pydantic import BaseModel, Field
from datetime import date
from enum import Enum
from typing import Optional


class Auditlogs(BaseModel):
    id: int
    user_id: int
    action: str
    timestamp: date
    details: Optional[str] = None

    class Config:
        from_attributes = True  # Allows Pydantic to read ORM data