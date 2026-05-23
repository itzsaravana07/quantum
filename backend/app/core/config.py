"""
Configuration management for Q SYNC application.
Handles environment variables and application settings.
"""

import os
from functools import lru_cache
from typing import Optional
from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # Application
    APP_NAME: str = "Q SYNC - Quantum Emergency Response Platform"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = Field(default=False, env="DEBUG")
    ENV: str = Field(default="development", env="ENV")
    
    # Server
    HOST: str = Field(default="0.0.0.0", env="HOST")
    PORT: int = Field(default=8000, env="PORT")
    RELOAD: bool = Field(default=False, env="RELOAD")
    WORKERS: int = Field(default=4, env="WORKERS")
    
    # Supabase
    SUPABASE_URL: str = Field(default="", env="SUPABASE_URL")
    SUPABASE_KEY: str = Field(default="", env="SUPABASE_KEY")
    SUPABASE_SERVICE_ROLE_KEY: str = Field(default="", env="SUPABASE_SERVICE_ROLE_KEY")
    SUPABASE_JWT_SECRET: str = Field(default="", env="SUPABASE_JWT_SECRET")
    
    # Database
    DATABASE_URL: Optional[str] = Field(default=None, env="DATABASE_URL")
    
    # JWT
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRATION_HOURS: int = 24
    JWT_REFRESH_EXPIRATION_DAYS: int = 7
    JWT_SECRET_KEY: str = Field(default="your-secret-key-change-in-production", env="JWT_SECRET_KEY")
    
    # Security
    BCRYPT_ROUNDS: int = 12
    CORS_ORIGINS: list = Field(default=["*"], env="CORS_ORIGINS")
    ALLOWED_HOSTS: list = Field(default=["*"], env="ALLOWED_HOSTS")
    
    # Rate Limiting
    RATE_LIMIT_ENABLED: bool = True
    RATE_LIMIT_REQUESTS: int = 100
    RATE_LIMIT_WINDOW_SECONDS: int = 60
    
    # File Upload
    MAX_UPLOAD_SIZE_MB: int = 100
    ALLOWED_AUDIO_FORMATS: list = ["wav", "mp3", "m4a", "flac", "ogg"]
    UPLOAD_DIR: str = "./uploads"
    AUDIO_UPLOAD_DIR: str = "./uploads/audio"
    
    # Whisper (Speech-to-Text)
    WHISPER_MODEL: str = "base"  # tiny, base, small, medium, large
    WHISPER_LANGUAGE: Optional[str] = None  # None for auto-detect
    
    # Redis (Optional for async workers)
    REDIS_URL: Optional[str] = Field(default=None, env="REDIS_URL")
    USE_REDIS: bool = Field(default=False, env="USE_REDIS")
    
    # Email Service
    SMTP_HOST: str = Field(default="smtp.gmail.com", env="SMTP_HOST")
    SMTP_PORT: int = Field(default=587, env="SMTP_PORT")
    SMTP_USER: str = Field(default="", env="SMTP_USER")
    SMTP_PASSWORD: str = Field(default="", env="SMTP_PASSWORD")
    SMTP_FROM_EMAIL: str = Field(default="noreply@qsync.com", env="SMTP_FROM_EMAIL")
    
    # SMS Service (Twilio)
    TWILIO_ACCOUNT_SID: str = Field(default="", env="TWILIO_ACCOUNT_SID")
    TWILIO_AUTH_TOKEN: str = Field(default="", env="TWILIO_AUTH_TOKEN")
    TWILIO_PHONE_NUMBER: str = Field(default="", env="TWILIO_PHONE_NUMBER")
    
    # Push Notifications
    FIREBASE_CONFIG: Optional[dict] = Field(default=None, env="FIREBASE_CONFIG")
    
    # Logging
    LOG_LEVEL: str = Field(default="INFO", env="LOG_LEVEL")
    LOG_FORMAT: str = "json"
    LOG_FILE: str = "./uploads/logs/app.log"
    
    # Monitoring
    ENABLE_METRICS: bool = True
    ENABLE_HEALTH_CHECK: bool = True
    METRICS_PORT: int = 9090
    
    # Feature Flags
    ENABLE_QUANTUM_FEATURES: bool = True
    ENABLE_VOICE_PROCESSING: bool = True
    ENABLE_OPTIMIZATION: bool = True
    ENABLE_REALTIME: bool = True
    
    class Config:
        """Pydantic config."""
        env_file = ".env"
        case_sensitive = True
        extra = "allow"


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()


# Export for easy access
settings = get_settings()
