"""
Project : InsightFlow AI Platform
Module  : Enterprise Intent Parser

Description
-----------
Converts natural language analytics questions into
structured business intents using the Enterprise
Metadata Catalog.

Author : Dr. Neha Dhole
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional

from analytics.metadata import CATALOG
from analytics.synonyms import (
    METRIC_SYNONYMS,
    DIMENSION_SYNONYMS,
    AGGREGATION_SYNONYMS
)


# ==========================================================
# Intent
# ==========================================================

@dataclass
class Intent:

    route: str = "unsupported"

    metric: Optional[str] = None

    dimension: Optional[str] = None

    aggregation: Optional[str] = None

    filters: List[Dict] = field(default_factory=list)

    confidence: float = 0.0

    original_question: str = ""


# ==========================================================
# Enterprise Intent Parser
# ==========================================================

class IntentParser:

    def __init__(self):

        self.catalog = CATALOG

        self.gold = self.catalog["gold_sales"]

    # ------------------------------------------------------

    def parse(
        self,
        question: str
    ) -> Intent:

        intent = Intent()

        intent.original_question = question

        if not question:

            return intent

        words = question.lower().split()

        # ==================================================
        # Metric Detection
        # ==================================================

        for word in words:

            metric = METRIC_SYNONYMS.get(word)

            if (
                metric
                and metric in self.gold.metrics
            ):

                intent.metric = metric

                break

        # ==================================================
        # Dimension Detection
        # ==================================================

        for word in words:

            dimension = DIMENSION_SYNONYMS.get(word)

            if (
                dimension
                and dimension in self.gold.dimensions
                and dimension != intent.metric
            ):

                intent.dimension = dimension

                break

        # ==================================================
        # Aggregation Detection
        # ==================================================

        for word in words:

            aggregation = AGGREGATION_SYNONYMS.get(word)

            if aggregation:

                intent.aggregation = aggregation

                break

        # ==================================================
        # Default Aggregation
        # ==================================================

        if (
            intent.metric
            and intent.aggregation is None
        ):

            metadata = self.gold.metrics.get(
                intent.metric
            )

            if metadata:

                intent.aggregation = (
                    metadata.aggregation
                )

        # ==================================================
        # Route
        # ==================================================

        if intent.metric:

            intent.route = "analytics"

        else:

            intent.route = "unsupported"

        # ==================================================
        # Confidence
        # ==================================================

        confidence = 0.0

        if intent.metric:

            confidence += 0.6

        if intent.dimension:

            confidence += 0.2

        if intent.aggregation:

            confidence += 0.2

        intent.confidence = round(
            confidence,
            2
        )

        return intent