"""
Project : InsightFlow AI Platform
Module  : Enterprise Reranker
"""

import logging

from rag.config import TOP_K

logger = logging.getLogger(__name__)


class Reranker:
    """
    Enterprise Reranker
    """

    def rerank(
        self,
        documents: list[dict]
    ) -> list[dict]:

        if not documents:

            logger.info(
                "No documents available for reranking."
            )

            return []

        unique_documents = {}

        for document in documents:

            text = str(
                document.get(
                    "text",
                    ""
                )
            ).strip()

            if not text:
                continue

            score = document.get("score")

            # ---------------------------------------
            # Production Safe
            # ---------------------------------------

            if score is None:
                score = 1.0

            document["score"] = float(score)

            if (
                text not in unique_documents
                or document["score"] >
                unique_documents[text]["score"]
            ):

                unique_documents[text] = document

        reranked = sorted(

            unique_documents.values(),

            key=lambda x: x["score"],

            reverse=True

        )

        logger.info(

            "Reranker selected %d documents.",

            len(reranked)

        )

        return reranked[:TOP_K]