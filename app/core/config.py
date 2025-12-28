from pydantic_settings import BaseSettings
from typing import List
import os
from pathlib import Path

class Settings(BaseSettings):
    # Info du projet
    PROJECT_NAME: str = "INSTI Labs API"
    API_V1_STR: str = "/api/v1"
    
    # Base de données MySQL
    DATABASE_URL: str = "mysql+pymysql://root:password@localhost:3306/insti_labs"
    DB_HOST: str = "localhost"
    DB_PORT: int = 3306
    DB_USER: str = "root"
    DB_PASSWORD: str = "password"
    DB_NAME: str = "insti_labs"
    
    # Sécurité JWT
    SECRET_KEY: str = "change-moi-en-production-123456789"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 10080  # 7 jours
    
    # CORS - Origins autorisées
    BACKEND_CORS_ORIGINS: List[str] = [
        "http://localhost:5173",  # Vite React
        "http://localhost:3000",  # React alternative
        "http://localhost:8000",  # Backend local
    ]
    
    # Configuration serveur
    DEBUG: bool = True
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    
    # Upload
    UPLOAD_DIR: str = "uploads/"
    MAX_FILE_SIZE: int = 5 * 1024 * 1024  # 5MB
    
    class Config:
        env_file = ".env"
        case_sensitive = True

# Instance unique de settings
settings = Settings()

# Créer le dossier uploads s'il n'existe pas
Path(settings.UPLOAD_DIR).mkdir(parents=True, exist_ok=True)