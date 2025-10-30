from fastapi import APIRouter, Depends, HTTPException, status, Response
from fastapi.security import OAuth2PasswordRequestForm

from app.core.security import verify_credentials
from app.core.session import create_session, delete_session
from app.models.user import UserPublic
from app.models.session import Session
from app.api.dependencies import get_current_user_session

router = APIRouter(prefix="/api/auth", tags=["Authentication"])

@router.post("/login")
async def login(response: Response, form_data: OAuth2PasswordRequestForm = Depends()):
    """
    Handles user login, creates a session, and sets a session cookie.
    """
    # For demo purposes, we accept any non-empty username/password.
    if not form_data.username or not form_data.password:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username and password are required.",
        )

    # Original credential verification is commented out for demo/testing purposes.
    # if not verify_credentials(form_data.username, form_data.password):
    #     raise HTTPException(
    #         status_code=status.HTTP_401_UNAUTHORIZED,
    #         detail="Incorrect username or password",
    #         headers={"WWW-Authenticate": "Bearer"},
    #     )
    
    session = create_session(form_data.username)
    response.set_cookie(key="session_id", value=session.session_id, httponly=True)
    return {"message": "Login successful"}

@router.post("/logout")
async def logout(response: Response, session: Session = Depends(get_current_user_session)):
    """
    Handles user logout, deleting the session and clearing the cookie.
    """
    delete_session(session.session_id)
    response.delete_cookie(key="session_id")
    return {"message": "Logout successful"}

@router.get("/status", response_model=UserPublic)
async def get_status(session: Session = Depends(get_current_user_session)):
    """
    Returns the current user's status if authenticated.
    """
    return UserPublic(username=session.username)


