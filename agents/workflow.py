"""
Project : InsightFlow AI Platform
Module  : Enterprise Workflow

Author  : Dr. Neha Dhole

Description
-----------
Enterprise Agentic Workflow using LangGraph.

Features
--------
1. Enterprise Router
2. Lazy-loaded Analytics
3. Lazy-loaded RAG
4. Zero Hallucination
5. Production Ready
"""

import logging

from langgraph.graph import END, StateGraph

from agents.analytics_agent import analytics_agent
from agents.router import QueryRouter
from agents.state import AgentState

logger = logging.getLogger(__name__)


class EnterpriseWorkflow:
    """
    Enterprise LangGraph Workflow.
    """

    def __init__(self):

        logger.info(
            "Initializing Enterprise Workflow..."
        )

        self.router = QueryRouter()

        # ------------------------------------------
        # Lazy initialization
        # ------------------------------------------

        self.knowledge_base = None

        self.rag = None

    # =====================================================
    # Router
    # =====================================================

    def router_node(
        self,
        state: AgentState
    ):

        decision = self.router.route(
            state["question"]
        )

        state["route"] = decision["route"]

        state["intent"] = decision["intent"]

        state["confidence"] = decision["confidence"]

        state["reason"] = decision["reason"]

        return state

    # =====================================================
    # Analytics
    # =====================================================

    def analytics_node(
        self,
        state: AgentState
    ):

        logger.info(
            "Executing Analytics..."
        )

        try:

            answer = analytics_agent.execute(
                state["question"]
            )

            state["answer"] = answer

            state["error"] = ""

        except Exception as ex:

            logger.exception(
                "Analytics Failed."
            )

            state["answer"] = (
                "No data available for the requested query."
            )

            state["error"] = str(ex)

        return state

    # =====================================================
    # RAG
    # =====================================================

    def rag_node(
        self,
        state: AgentState
    ):

        logger.info(
            "Executing Enterprise RAG..."
        )

        try:

            # --------------------------------------
            # Lazy loading
            # --------------------------------------

            if self.knowledge_base is None:

                logger.info(
                    "Loading Knowledge Base..."
                )

                from rag.knowledge_base_manager import (
                    KnowledgeBaseManager,
                )

                self.knowledge_base = (

                    KnowledgeBaseManager.get_instance()

                )

            if self.rag is None:

                logger.info(
                    "Loading RAG Pipeline..."
                )

                from rag.rag_pipeline import (
                    RAGPipeline,
                )

                self.rag = RAGPipeline(

                    self.knowledge_base

                )

            answer = self.rag.ask(

                state["question"]

            )

            state["answer"] = answer

            state["error"] = ""

        except Exception as ex:

            logger.exception(
                "RAG Failed."
            )

            state["answer"] = (

                "No data available for the requested query."

            )

            state["error"] = str(ex)

        return state

    # =====================================================
    # No Data
    # =====================================================

    def no_data_node(
        self,
        state: AgentState
    ):

        state["answer"] = (

            "No data available for the requested query."

        )

        state["error"] = ""

        return state

    # =====================================================
    # Decision
    # =====================================================

    def decide_route(
        self,
        state: AgentState
    ):

        route = state["route"]

        if route == "analytics":

            return "analytics"

        if route == "rag":

            return "rag"

        return "no_data"

    # =====================================================
    # Build
    # =====================================================

    def build(self):

        graph = StateGraph(

            AgentState

        )

        graph.add_node(

            "router",

            self.router_node

        )

        graph.add_node(

            "analytics",

            self.analytics_node

        )

        graph.add_node(

            "rag",

            self.rag_node

        )

        graph.add_node(

            "no_data",

            self.no_data_node

        )

        graph.set_entry_point(

            "router"

        )

        graph.add_conditional_edges(

            "router",

            self.decide_route,

            {

                "analytics": "analytics",

                "rag": "rag",

                "no_data": "no_data",

            },

        )

        graph.add_edge(

            "analytics",

            END

        )

        graph.add_edge(

            "rag",

            END

        )

        graph.add_edge(

            "no_data",

            END

        )

        logger.info(

            "Enterprise Workflow Ready."

        )

        return graph.compile()