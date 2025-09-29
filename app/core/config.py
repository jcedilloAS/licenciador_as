from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    PROJECT_NAME: str = "Licenciador AduanaSoft"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    DESCRIPTION: str = "Sistema de gestión de licencias para productos AduanaSoft"
    
    # Database - SE ALIMENTA DEL .env
    DATABASE_URL: str
    
    # Security
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440
    
    # CORS
    BACKEND_CORS_ORIGINS: List[str] = []
    
    # Environment
    ENVIRONMENT: str = "development"
    
    # Timezone
    TIMEZONE: str = "America/Guatemala"
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()