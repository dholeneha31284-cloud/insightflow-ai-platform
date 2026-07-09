"""
Project : InsightFlow AI Platform
Module  : RAG Pipeline

Purpose
-------
Enterprise Retrieval-Augmented Generation Pipeline.

Responsibilities
----------------
1. Retrieve relevant documents
2. Validate retrieval results
3. Build grounded prompt
4. Generate answer
5. Prevent hallucinations
"""

import logging

from rag.exceptions import RetrievalError
from rag.hybrid_search import HybridSearch
from rag.keyword_search import KeywordSearch
from rag.knowledge_base import KnowledgeBase
from rag.llm_service import LLMService
from rag.prompt_builder import PromptBuilder
from rag.reranker import Reranker
from rag.semantic_search import SemanticSearch

logger = logging.getLogger(__name__)


class RAGPipeline:
    """
    Enterprise RAG Pipeline.
    """

    MIN_DOCUMENTS = 1

    def __init__(
        self,
        knowledge_base: KnowledgeBase
    ):

        self.knowledge_base = knowledge_base

        self.reranker = Reranker()

        self.prompt_builder = PromptBuilder()

        self.llm = LLMService()

    def ask(
        self,
        question: str
    ) -> str:
        """
        Execute Enterprise RAG workflow.
        """

        if not question or not question.strip():
            raise RetrievalError(
                "Question cannot be empty."
            )

        try:

            logger.info("Executing Enterprise RAG Pipeline")

            # ---------------------------------------------
            # Knowledge Base
            # ---------------------------------------------

            vector_store = (
                self.knowledge_base.get_vector_store()
            )

            documents = (
                self.knowledge_base.get_documents()
            )

            if not documents:

                logger.warning(
                    "Knowledge base is empty."
                )

                return (
                    "No data available for the requested query."
                )

            # ---------------------------------------------
            # Retrieval Engines
            # ---------------------------------------------

            semantic_search = SemanticSearch(
                vector_store,
                documents
            )

            keyword_search = KeywordSearch(
                documents
            )

            hybrid_search = HybridSearch(
                semantic_search,
                keyword_search
            )

            # ---------------------------------------------
            # Retrieve Documents
            # ---------------------------------------------

            retrieved_documents = (
                hybrid_search.search(question)
            )

            if (
                retrieved_documents is None
                or len(retrieved_documents)
                < self.MIN_DOCUMENTS
            ):

                logger.info(
                    "No relevant documents retrieved."
                )

                return (
                    "No data available for the requested query."
                )

            # ---------------------------------------------
            # Rerank
            # ---------------------------------------------

            retrieved_documents = (
                self.reranker.rerank(
                    retrieved_documents
                )
            )

            if not retrieved_documents:

                logger.info(
                    "No documents after reranking."
                )

                return (
                    "No data available for the requested query."
                )

            # ---------------------------------------------
            # Prompt
            # ---------------------------------------------

            prompt = self.prompt_builder.build(
                question,
                retrieved_documents
            )

            if not prompt:

                logger.warning(
                    "Prompt generation failed."
                )

                return (
                    "No data available for the requested query."
                )

            # ---------------------------------------------
            # LLM
            # ---------------------------------------------

            answer = self.llm.generate_answer(
                prompt
            )

            if (
                answer is None
                or not answer.strip()
            ):

                logger.info(
                    "LLM returned empty answer."
                )

                return (
                    "No data available for the requested query."
                )

            return answer

        except RetrievalError:
            raise

        except Exception:

            logger.exception(
                "Enterprise RAG Pipeline Failed."
            )

            return (
                "No data available for the requested query."
            )