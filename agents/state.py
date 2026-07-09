"""
Project : InsightFlow AI Platform
Module  : Agent State

Author  : Dr. Neha Dhole

Description
-----------
Shared state used across the LangGraph workflow.
"""

from typing import TypedDict


class AgentState(TypedDict):
    """
    Shared state exchanged between all LangGraph nodes.
    """

    # -------------------------------
    # Input
    # -------------------------------

    question: str

    # -------------------------------
    # Router
    # -------------------------------

    route: str

    intent: str

    confidence: float

    reason: str

    # -------------------------------
    # Response
    # -------------------------------

    answer: str

    # -------------------------------
    # RAG Context
    # -------------------------------

    retrieved_context: list

    structured_data: str

    prompt: str

    # -------------------------------
    # Metadata
    # -------------------------------

    execution_time: float

    error: str