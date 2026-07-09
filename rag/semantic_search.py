"""
Project : InsightFlow AI Platform
Module  : Semantic Search

Author  : Dr. Neha Dhole

Description
-----------
Enterprise Semantic Search using FAISS Vector Store.

Responsibilities
----------------
1. Perform semantic similarity search
2. Attach document metadata
3. Return similarity score (future-ready)
4. Handle failures gracefully
"""

import logging

from rag.config import TOP_K

logger = logging.getLogger(__name__)


class SemanticSearch:
    """
    Enterprise Semantic Search.
    """

    def __init__(
        self,
        vector_store,
        documents
    ):

        self.vector_store = vector_store

        self.document_lookup = {
            doc["text"]: doc.get("metadata", {})
            for doc in documents
        }

    # ------------------------------------------------------

    def search(
        self,
        query: str
    ) -> list[dict]:
        """
        Execute semantic similarity search.
        """

        if not query or not query.strip():

            logger.warning("Empty semantic search query.")

            return []

        try:

            logger.info("Executing semantic search...")

            results = self.vector_store.similarity_search(
                query=query,
                k=TOP_K
            )

            if not results:

                logger.info("No semantic search results found.")

                return []

            final_results = []

            for result in results:

                text = result.page_content.strip()

                metadata = self.document_lookup.get(
                    text,
                    {}
                )

                final_results.append(
                    {
                        "text": text,
                        "metadata": metadata,

                        # Placeholder for future similarity score
                        "score": None
                    }
                )

            logger.info(
                "Semantic Search returned %d documents.",
                len(final_results)
            )

            return final_results

        except Exception:

            logger.exception(
                "Semantic Search failed."
            )

            return []