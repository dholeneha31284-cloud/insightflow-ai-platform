"""
Project : InsightFlow AI Platform
Module  : API Models

Purpose
-------
Enterprise-grade Pydantic request and response models.

Supports
--------
1. Analytics (Databricks Gold Layer)
2. Documentation (RAG)
3. Zero Hallucination Policy
4. Standard API Responses
"""

from datetime import datetime
from typing import Literal, Optional
from uuid import uuid4

from pydantic import BaseModel, ConfigDict, Field, field_validator


# ==========================================================
# Chat Request
# ==========================================================

class ChatRequest(BaseModel):
    """
    User chat request.
    """

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True
    )

    question: str = Field(
        ...,
        min_length=2,
        max_length=1000,
        description="User question"
    )

    @field_validator("question")
    @classmethod
    def validate_question(cls, value: str) -> str:
        """
        Ensure question is not empty.
        """
        if not value.strip():
            raise ValueError("Question cannot be empty.")
        return value


# ==========================================================
# Chat Response
# ==========================================================

class ChatResponse(BaseModel):
    """
    Standard API response.
    """

    model_config = ConfigDict(
        extra="ignore"
    )

    request_id: str = Field(
        default_factory=lambda: str(uuid4()),
        description="Unique request identifier"
    )

    timestamp: datetime = Field(
        default_factory=datetime.utcnow,
        description="Response timestamp"
    )

    status: Literal[
        "success",
        "no_data",
        "error"
    ]

    answer: str

    route: Literal[
    "analytics",
    "rag",
    "no_data",
    "documentation"
]

    source: Optional[str] = Field(
        default=None,
        description="Gold table name or document name"
    )

    source_count: int = Field(
        default=0,
        ge=0
    )

    confidence: float = Field(
        default=0.0,
        ge=0.0,
        le=1.0
    )

    execution_time_ms: Optional[int] = Field(
        default=None,
        ge=0
    )

    error: Optional[str] = None


# ==========================================================
# Upload Response
# ==========================================================

class UploadResponse(BaseModel):
    """
    Document upload response.
    """

    model_config = ConfigDict(
        extra="ignore"
    )

    filename: str

    status: Literal[
        "success",
        "failed"
    ]

    message: str

    chunks_indexed: int = Field(
        default=0,
        ge=0
    )