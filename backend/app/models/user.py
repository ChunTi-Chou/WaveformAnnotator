from pydantic import BaseModel, Field

class UserBase(BaseModel):
    """
    Base model for a user, containing common attributes.
    """
    username: str = Field(..., min_length=3, max_length=50)
    email: str | None = None

class UserCreate(UserBase):
    """
    Model for creating a new user, includes the password.
    """
    password: str

class UserInDB(UserBase):
    """
    Model for user data as stored in the database, includes the hashed password.
    """
    hashed_password: str

class UserPublic(UserBase):
    """
    Model for user data that is safe to expose to the public.
    """
    pass

