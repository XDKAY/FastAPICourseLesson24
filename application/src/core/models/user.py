from datetime import datetime, timezone
from uuid import uuid4

from pydantic import BaseModel, Field


class UserOrmModel(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    role: str = "user"
    username: str
    hashed_password: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
