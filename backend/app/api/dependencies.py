from typing import Optional
from fastapi import Depends, HTTPException, status, Cookie

from app.core.session import get_session as get_session_data
from app.models.session import Session


async def get_current_user_session(session_id: Optional[str] = Cookie(None)) -> Session:
    """
    Dependency to get the current user's session from the session_id cookie.
    
    Raises:
        HTTPException: 401 Unauthorized if the session is invalid or not found.
        
    Returns:
        The user's session data.
    """
    if session_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    session = get_session_data(session_id)
    if session is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Session expired or invalid",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return session
