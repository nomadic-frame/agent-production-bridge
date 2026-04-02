"""Configuration management for Agent Production Bridge."""

from functools import lru_cache
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # Database
    database_url: str = "postgresql://postgres:postgres@localhost:5432/agentbridge"
    
    # Cache
    redis_url: str = "redis://localhost:6379/0"
    
    # Temporal
    temporal_host: str = "localhost:7233"
    
    # Security
    jwt_secret: str = "dev-secret"
    encryption_key: Optional[str] = None
    
    # External APIs
    openai_api_key: Optional[str] = None
    anthropic_api_key: Optional[str] = None
    pinecone_api_key: Optional[str] = None
    pinecone_environment: Optional[str] = None
    
    # Deployment
    aws_access_key_id: Optional[str] = None
    aws_secret_access_key: Optional[str] = None
    gcp_project_id: Optional[str] = None
    azure_subscription_id: Optional[str] = None
    
    # Monitoring
    sendgrid_api_key: Optional[str] = None
    slack_webhook_url: Optional[str] = None
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()
