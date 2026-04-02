"""FastAPI application entry point for Agent Production Bridge."""

from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import logging

from src.core.config import Settings, get_settings

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan handler."""
    logger.info("Starting Agent Production Bridge...")
    yield
    logger.info("Shutting down Agent Production Bridge...")


app = FastAPI(
    title="Agent Production Bridge",
    description="Transform agent prototypes into production-ready infrastructure",
    version="0.1.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "version": "0.1.0"}


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "service": "Agent Production Bridge",
        "version": "0.1.0",
        "docs": "/docs",
        "features": [
            "adapter-generator",
            "quality-guardrails",
            "workflow-builder",
            "observability",
            "deployment"
        ]
    }


# Import and include routers (will be implemented in subsequent phases)
# from src.api.routers import adapters, guardrails, workflows, deployments, observability
# app.include_router(adapters.router, prefix="/v1/adapters", tags=["adapters"])
# app.include_router(guardrails.router, prefix="/v1/guardrails", tags=["guardrails"])
# app.include_router(workflows.router, prefix="/v1/workflows", tags=["workflows"])
# app.include_router(deployments.router, prefix="/v1/deployments", tags=["deployments"])
# app.include_router(observability.router, prefix="/v1/observability", tags=["observability"])
