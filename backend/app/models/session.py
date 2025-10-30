from pydantic import BaseModel, Field
import uuid
from datetime import datetime, timedelta

class Session(BaseModel):
    """
    Represents a user session.
    """
    session_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    username: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    expires_at: datetime = Field(default_factory=lambda: datetime.utcnow() + timedelta(hours=1))

class SessionData(BaseModel):
    """
    Data stored within a session.
    """
    username: str
