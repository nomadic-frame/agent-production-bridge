"""Pydantic models for guardrails."""

from typing import Optional, Dict, Any
from pydantic import BaseModel, Field
from datetime import datetime
from enum import Enum


class GuardrailsEventType(str, Enum):
    HALLUCINATION = "hallucination"
    LOOP = "loop"
    QUALITY = "quality"


class GuardrailsDecision(str, Enum):
    BLOCKED = "blocked"
    WARNED = "warned"
    ALLOWED = "allowed"


class GuardrailsConfig(BaseModel):
    """Guardrails configuration."""
    hallucination_threshold: float = Field(0.7, ge=0, le=1)
    loop_detection_iterations: int = Field(5, ge=1)
    quality_variance_threshold: float = Field(0.15, ge=0, le=1)
    auto_correction_enabled: bool = True


class GuardrailsEvent(BaseModel):
    """Guardrails event record."""
    id: Optional[str] = None
    event_type: GuardrailsEventType
    agent_id: Optional[str] = None
    workflow_execution_id: Optional[str] = None
    input_hash: Optional[str] = None
    output_sample: Optional[str] = None
    confidence_score: Optional[float] = None
    decision: GuardrailsDecision
    timestamp: datetime = Field(default_factory=datetime.utcnow)
