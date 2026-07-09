"""
Project : InsightFlow AI Platform

Enterprise FastAPI Application

Purpose
-------
Main entry point for the REST API.
"""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.responses import JSONResponse

from api.routes import router


# ==========================================================
# Logging Configuration
# ==========================================================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)

logger = logging.getLogger("InsightFlow")


# ==========================================================
# Application Lifecycle
# ==========================================================

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application startup and shutdown events.
    """

    logger.info("========================================")
    logger.info("Starting InsightFlow AI Platform...")
    logger.info("API is ready.")
    logger.info("========================================")

    yield

    logger.info("========================================")
    logger.info("Stopping InsightFlow AI Platform...")
    logger.info("========================================")


# ==========================================================
# FastAPI Application
# ==========================================================

app = FastAPI(
    title="InsightFlow AI Platform",
    description="Enterprise AI Platform with Databricks Gold Layer and RAG",
    version="1.0.0",
    lifespan=lifespan,
)

# ==========================================================
# Register Routes
# ==========================================================

app.include_router(router)


# ==========================================================
# Root Endpoint
# ==========================================================

@app.get("/", tags=["Health"])
def home():
    """
    Root endpoint.
    """

    return {
        "application": "InsightFlow AI Platform",
        "version": "1.0.0",
        "status": "Running",
    }


# ==========================================================
# Health Check
# ==========================================================

@app.get("/health", tags=["Health"])
def health():
    """
    Health check endpoint.
    """

    return {
        "status": "healthy",
        "service": "InsightFlow AI Platform",
    }


# ==========================================================
# Global Exception Handler
# ==========================================================

@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """
    Handles unexpected exceptions.
    """

    logger.exception("Unhandled Exception: %s", str(exc))

    return JSONResponse(
        status_code=500,
        content={
            "status": "error",
            "message": "Internal server error.",
        },
    )