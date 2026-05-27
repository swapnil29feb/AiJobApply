from pydantic import BaseModel, Field
from datetime import date
from enum import Enum
from typing import Optional


class PortalsCredentials(BaseModel):
    id: int
    user_id: int
    portal_name: str
    encrypted_username: str
    encrypted_password: str