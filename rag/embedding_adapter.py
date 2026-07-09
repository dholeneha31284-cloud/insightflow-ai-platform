"""
Project : InsightFlow AI Platform
Module  : Embedding Adapter

Author  : Dr. Neha Dhole

Description
-----------
LangChain-compatible Gemini Embedding Adapter.

Responsibilities
----------------
1. Generate document embeddings
2. Generate query embeddings
3. Validate inputs
4. Handle failures
5. Provide enterprise logging
"""

import logging

from langchain_core.embeddings import Embeddings

from rag.embedding_service import EmbeddingService

logger = logging.getLogger(__name__)


class GeminiEmbeddingAdapter(Embeddings):
    """
    Enterprise Gemini Embedding Adapter.
    """

    def __init__(self):

        self.embedding_service = EmbeddingService()

        logger.info("Gemini Embedding Adapter Initialized.")

    # --------------------------------------------------

    def embed_documents(
        self,
        texts: list[str]
    ) -> list[list[float]]:
        """
        Generate embeddings for documents.
        """

        if not texts:

            logger.warning(
                "No documents supplied for embedding."
            )

            return []

        embeddings = []

        try:

            for text in texts:

                text = text.strip()

                if not text:
                    continue

                embedding = (
                    self.embedding_service.generate_embedding(
                        text
                    )
                )

                embeddings.append(embedding)

            logger.info(
                "Generated %d document embeddings.",
                len(embeddings)
            )

            return embeddings

        except Exception:

            logger.exception(
                "Document embedding generation failed."
            )

            raise

    # --------------------------------------------------

    def embed_query(
        self,
        query: str
    ) -> list[float]:
        """
        Generate embedding for user query.
        """

        if not query or not query.strip():

            raise ValueError(
                "Query cannot be empty."
            )

        try:

            logger.info(
                "Generating query embedding."
            )

            return (
                self.embedding_service.generate_embedding(
                    query.strip()
                )
            )

        except Exception:

            logger.exception(
                "Query embedding generation failed."
            )

            raise