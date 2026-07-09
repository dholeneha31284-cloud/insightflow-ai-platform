"""
Project : InsightFlow AI Platform
Module  : Enterprise Query Router

Description
-----------
Routes user questions to

1. Documentation (RAG)
2. Analytics (Gold Layer)
3. Unsupported
"""

import logging

logger = logging.getLogger(__name__)


class QueryRouter:

    # ----------------------------------------------------
    # DOCUMENT KEYWORDS
    # Checked FIRST to avoid
    # "subscription guide" -> analytics
    # ----------------------------------------------------

    DOCUMENT_KEYWORDS = {

        "faq",
        "refund",
        "refund policy",
        "policy",
        "guide",
        "subscription guide",
        "documentation",
        "document",
        "manual",
        "pdf",
        "cancel",
        "cancellation",
        "renew",
        "renewal",
        "activate",
        "activation"

    }

    # ----------------------------------------------------
    # ANALYTICS KEYWORDS
    # ----------------------------------------------------

    ANALYTICS_KEYWORDS = {

        "revenue",
        "sales",
        "customer",
        "customers",
        "payment",
        "payments",
        "subscription",
        "subscriptions",
        "product",
        "products",
        "support",
        "ticket",
        "tickets",
        "dashboard",
        "analytics",
        "report",
        "trend",
        "growth",
        "kpi",
        "profit",
        "amount",
        "price",
        "transaction",
        "transactions",
        "active",
        "expired"

    }

    def __init__(self):

        logger.info(
            "Enterprise Query Router Initialized."
        )

    def route(
        self,
        question: str
    ) -> dict:

        question = question.lower().strip()

        logger.info(
            "Routing Question: %s",
            question
        )

        # ==================================================
        # DOCUMENTS
        # ==================================================

        for keyword in sorted(
            self.DOCUMENT_KEYWORDS,
            key=len,
            reverse=True
        ):

            if keyword in question:

                logger.info(
                    "Document Route Selected."
                )

                return {

                    "route": "rag",

                    "intent": "documentation",

                    "confidence": 0.98,

                    "reason": f"Matched document keyword '{keyword}'"

                }

        # ==================================================
        # ANALYTICS
        # ==================================================

        for keyword in sorted(
            self.ANALYTICS_KEYWORDS,
            key=len,
            reverse=True
        ):

            if keyword in question:

                logger.info(
                    "Analytics Route Selected."
                )

                return {

                    "route": "analytics",

                    "intent": "analytics",

                    "confidence": 0.99,

                    "reason": f"Matched analytics keyword '{keyword}'"

                }

        # ==================================================
        # UNSUPPORTED
        # ==================================================

        logger.info(
            "Unsupported enterprise question."
        )

        return {

            "route": "no_data",

            "intent": "unknown",

            "confidence": 0.0,

            "reason": "Unsupported enterprise domain"

        }