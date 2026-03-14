"""
Settings module - loads environment variables with pydantic
"""

from pydantic_settings import BaseSettings
from typing import Optional
import os
from dotenv import load_dotenv

load_dotenv()


class Settings(BaseSettings):
    # Application
    NODE_ENV: str = "development"
    FRONTEND_URL: str = "http://localhost:3000"
    BACKEND_URL: str = "http://localhost:8000"
    DEBUG_MODE: bool = True

    # Database
    MONGODB_URI: str = "mongodb://localhost:27017/interviewai"
    DATABASE_NAME: str = "interviewai"

    # Redis
    REDIS_URL: str = "redis://localhost:6379"

    # AWS S3
    AWS_ACCESS_KEY_ID: str = ""
    AWS_SECRET_ACCESS_KEY: str = ""
    AWS_REGION: str = "us-east-1"
    AWS_S3_BUCKET_NAME: str = "interviewai-videos"

    # AI/ML API Keys
    OPENAI_API_KEY: str = ""
    ANTHROPIC_API_KEY: str = ""
    GOOGLE_API_KEY: str = ""
    AZURE_FACE_API_KEY: str = ""
    AZURE_FACE_ENDPOINT: str = ""

    # Authentication
    JWT_SECRET_KEY: str = "your-super-secret-jwt-key-here-change-this"
    JWT_EXPIRATION_HOURS: int = 24
    BCRYPT_ROUNDS: int = 12

    # Email
    SMTP_HOST: str = "smtp.gmail.com"
    SMTP_PORT: int = 587
    SMTP_USERNAME: str = ""
    SMTP_PASSWORD: str = ""

    # Video Processing
    MAX_VIDEO_SIZE_MB: int = 500
    VIDEO_RETENTION_DAYS: int = 7
    FFMPEG_PATH: str = "ffmpeg"

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
