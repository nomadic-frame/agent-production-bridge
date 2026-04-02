"""Pydantic models for workflows."""

from typing import Optional, Dict, Any, List
from pydantic import BaseModel, Field
from datetime import datetime
from enum import Enum


class WorkflowStatus(str, Enum):
    DRAFT = "draft"
    ACTIVE = "active"
    PAUSED = "paused"
    ARCHIVED = "archived"


class WorkflowNode(BaseModel):
    """A node in the workflow."""
    id: str
    type: str  # Agent, API Call, Decision, Human Approval, Delay, End
    position: Dict[str, float]  # x, y coordinates
    data: Dict[str, Any]  # Node-specific data


class WorkflowEdge(BaseModel):
    """An edge connecting nodes."""
    id: str
    source: str
    target: str
    label: Optional[str] = None


class WorkflowDefinition(BaseModel):
    """Workflow definition for visual builder."""
    nodes: List[WorkflowNode]
    edges: List[WorkflowEdge]


class WorkflowCreate(BaseModel):
    """Create workflow request."""
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    definition: WorkflowDefinition


class WorkflowResponse(BaseModel):
    """Workflow response model."""
    id: str
    name: str
    description: Optional[str]
    definition: WorkflowDefinition
    status: WorkflowStatus
    created_by: Optional[str]
    created_at: datetime
    updated_at: datetime
