"""
Project : InsightFlow AI Platform
Module  : Hybrid Search

Author  : Dr. Neha Dhole

Description
-----------
Enterprise Hybrid Search Engine.

Responsibilities
----------------
1. Execute Semantic Search
2. Execute Keyword Search
3. Merge Results
4. Remove Duplicates
5. Rank Documents
6. Return Top-K Documents
"""

import logging

from rag.config import TOP_K

logger = logging.getLogger(__name__)


class HybridSearch:
    """
    Enterprise Hybrid Search.
    """

    def __init__(
        self,
        semantic_search,
        keyword_search
    ):

        self.semantic_search = semantic_search
        self.keyword_search = keyword_search

    # --------------------------------------------------

    def search(
        self,
        query: str
    ) -> list[dict]:
        """
        Execute Hybrid Search.
        """

        if not query or not query.strip():

            logger.warning("Empty search query received.")

            return []

        try:

            logger.info(
                "Executing Hybrid Search..."
            )

            semantic_results = (
                self.semantic_search.search(query)
            )

            keyword_results = (
                self.keyword_search.search(query)
            )

            merged = {}

            # ==========================================
            # Semantic Results (Highest Priority)
            # ==========================================

            for document in semantic_results:

                text = document.get("text", "").strip()

                if not text:
                    continue

                merged[text] = document

            # ==========================================
            # Keyword Results
            # ==========================================

            for document in keyword_results:

                text = document.get("text", "").strip()

                if not text:
                    continue

                if text not in merged:

                    merged[text] = document

            results = list(merged.values())

            if not results:

                logger.info(
                    "No matching enterprise documents found."
                )

                return []

            logger.info(
                "Hybrid Search returned %d documents.",
                len(results)
            )

            return results[:TOP_K]

        except Exception:

            logger.exception(
                "Hybrid Search failed."
            )

            return []