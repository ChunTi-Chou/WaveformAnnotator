"""Application configuration settings."""
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings."""
    
    # Security
    SECRET_KEY: str = "dev-secret-key-change-in-production"
    SESSION_TIMEOUT: int = 1800  # 30 minutes in seconds
    
    # CORS
    ALLOWED_ORIGINS: list[str] = [
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ]
    
    # File Upload
    MAX_FILE_SIZE: int = 10485760  # 10MB in bytes
    
    # Application
    APP_NAME: str = "ECG Waveform Annotator"
    DEBUG: bool = True
    
    class Config:
        """Pydantic config."""
        env_file = ".env"


# Global settings instance
settings = Settings()
