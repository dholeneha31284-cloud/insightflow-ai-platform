"""
Project : InsightFlow AI Platform
Module  : Enterprise Analytics Agent

Author  : Dr. Neha Dhole

Description
-----------
Enterprise Analytics Agent.

Responsibilities
----------------
1. Parse user intent
2. Create execution plan
3. Validate execution plan
4. Execute analytics
5. Return enterprise response
"""

import logging

from analytics.intent_parser import IntentParser
from analytics.analytics_planner import AnalyticsPlanner
from analytics.validator import AnalyticsValidator

from agents.services.analytics_service import (
    AnalyticsService,
    AnalyticsResponse,
)

logger = logging.getLogger(__name__)


class AnalyticsAgent:
    """
    Enterprise Analytics Agent.
    """

    def __init__(self):

        logger.info(
            "Initializing Analytics Agent..."
        )

        self.parser = IntentParser()

        self.planner = AnalyticsPlanner()

        self.validator = AnalyticsValidator()

        self.service = AnalyticsService()

    # ------------------------------------------------------

    def execute(
        self,
        question: str
    ) -> str:

        if not question.strip():

            return "No data available for the requested query."

        try:

            # ------------------------------------------
            # Parse Intent
            # ------------------------------------------

            intent = self.parser.parse(question)

            # ------------------------------------------
            # Build Plan
            # ------------------------------------------

            plan = self.planner.create_plan(intent)

            # ------------------------------------------
            # Validate
            # ------------------------------------------

            validation = self.validator.validate(plan)

            if not validation.valid:

                logger.warning(validation.message)

                return "No data available for the requested query."

            # ------------------------------------------
            # Execute
            # ------------------------------------------

            response: AnalyticsResponse = (

                self.service.ask(

                    question,

                    plan

                )

            )

            if (

                response.success

                and response.answer

            ):

                return response.answer

            return "No data available for the requested query."

        except Exception:

            logger.exception(

                "Analytics Agent failed."

            )

            return "No data available for the requested query."


analytics_agent = AnalyticsAgent()