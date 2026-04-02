"""Pydantic models for adapters."""

from typing import Optional, Dict, Any
from pydantic import BaseModel, Field
from datetime import datetime
from enum import Enum


class AdapterType(str, Enum):
    REST = "rest"
    GRAPHQL = "graphql"
    DATABASE = "database"


class AuthType(str, Enum):
    OAUTH = "oauth"
    API_KEY = "api_key"
    BASIC = "basic"
    SAML = "saml"


class AdapterCreate(BaseModel):
    """Create adapter request."""
    name: str = Field(..., min_length=1, max_length=255)
    type: AdapterType
    source_url: Optional[str] = None
    language: str = "python"  # or "nodejs"
    auth_type: Optional[AuthType] = None
    auth_config: Optional[Dict[str, Any]] = None


class AdapterResponse(BaseModel):
    """Adapter response model."""
    id: str
    name: str
    type: AdapterType
    source_url: Optional[str]
    generated_code: Optional[str]
    language: str
    auth_type: Optional[AuthType]
    created_at: datetime
    updated_at: datetime
