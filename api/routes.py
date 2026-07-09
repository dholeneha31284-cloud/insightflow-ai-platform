"""
Project : InsightFlow AI Platform
Module  : API Routes

Purpose
-------
Enterprise REST API endpoints.
"""

import logging
import time

from fastapi import APIRouter, HTTPException, status

from api.dependencies import workflow
from api.models import ChatRequest, ChatResponse

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/api",
    tags=["InsightFlow AI"]
)


# ==========================================================
# Enterprise Chat Endpoint
# ==========================================================

@router.post(
    "/chat",
    response_model=ChatResponse,
    summary="Enterprise Chat Endpoint"
)
def chat(request: ChatRequest):
    """
    Enterprise AI Chat Endpoint.

    Flow
    ----
    User
        ↓
    LangGraph Router
        ↓
    Analytics OR RAG
        ↓
    Standard Response
    """

    print("=" * 60)
    print("CHAT ENDPOINT HIT")
    print("Question :", request.question)
    print("=" * 60)

    start_time = time.perf_counter()

    try:

        logger.info(
            "Received Question : %s",
            request.question
        )

        result = workflow.invoke(
            {
                "question": request.question
            }
        )

        execution_time = int(
            (time.perf_counter() - start_time) * 1000
        )

        print("Workflow Result")
        print(result)

        if (
            result is None
            or not isinstance(result, dict)
            or not result.get("answer")
        ):

            logger.warning(
                "No data returned."
            )

            return ChatResponse(

                status="no_data",

                answer="No data available for the requested query.",

                route="no_data",

                source=None,

                source_count=0,

                confidence=0.0,

                execution_time_ms=execution_time,

                error=None

            )

        return ChatResponse(

            status="success",

            answer=result.get("answer"),

            route=result.get(
                "route",
                "no_data"
            ),

            source=result.get(
                "source"
            ),

            source_count=result.get(
                "source_count",
                0
            ),

            confidence=result.get(
                "confidence",
                0.0
            ),

            execution_time_ms=execution_time,

            error=result.get(
                "error"
            )

        )

    except HTTPException:
        raise

    except Exception as ex:

        logger.exception(
            "Unexpected server error."
        )

        print(ex)

        raise HTTPException(

            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,

            detail=str(ex)

        )