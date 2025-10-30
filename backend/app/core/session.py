from datetime import datetime
from typing import Dict, Optional

from app.models.session import Session

# In-memory database for sessions
_sessions: Dict[str, Session] = {}


def create_session(username: str) -> Session:
    """
    Creates a new session for a user.
    
    Args:
        username: The username for which to create the session.
        
    Returns:
        The newly created session object.
    """
    session = Session(username=username)
    _sessions[session.session_id] = session
    return session


def get_session(session_id: str) -> Optional[Session]:
    """
    Retrieves a session by its ID.
    
    Args:
        session_id: The ID of the session to retrieve.
        
    Returns:
        The session object if found and not expired, otherwise None.
    """
    session = _sessions.get(session_id)
    if session and session.expires_at > datetime.utcnow():
        return session
    # If session is expired, remove it
    if session:
        delete_session(session_id)
    return None


def delete_session(session_id: str) -> None:
    """
    Deletes a session by its ID.
    
    Args:
        session_id: The ID of the session to delete.
    """
    if session_id in _sessions:
        del _sessions[session_id]

