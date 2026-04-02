"""Custom exceptions for Agent Production Bridge."""


class AgentBridgeException(Exception):
    """Base exception for the application."""
    pass


class AdapterGenerationError(AgentBridgeException):
    """Raised when adapter generation fails."""
    pass


class GuardrailsViolation(AgentBridgeException):
    """Raised when guardrails detect an issue."""
    pass


class WorkflowExecutionError(AgentBridgeException):
    """Raised when workflow execution fails."""
    pass


class DeploymentError(AgentBridgeException):
    """Raised when deployment fails."""
    pass
