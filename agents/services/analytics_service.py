"""
Project : InsightFlow AI Platform
Module  : Enterprise Analytics Service

Author  : Dr. Neha Dhole

Description
-----------
Executes validated analytics execution plans
against the Enterprise Gold Layer.
"""

from dataclasses import dataclass
from typing import Optional
import logging
import time

from analytics.metadata import CATALOG
from analytics.analytics_planner import ExecutionPlan
from agents.services.gold_data_service import gold_data_service

logger = logging.getLogger(__name__)


# ==========================================================
# Analytics Response
# ==========================================================

@dataclass
class AnalyticsResponse:

    success: bool
    question: str
    answer: str
    execution_time: float
    backend: str
    error: Optional[str] = None


# ==========================================================
# Analytics Service
# ==========================================================

class AnalyticsService:

    def __init__(self):

        self.backend = "Enterprise Gold Layer"
        self.catalog = CATALOG

    # ------------------------------------------------------

    def ask(
        self,
        question: str,
        plan: ExecutionPlan
    ) -> AnalyticsResponse:

        start = time.time()

        try:

            answer = self.execute(
                question,
                plan
            )

            return AnalyticsResponse(

                success=True,

                question=question,

                answer=answer,

                execution_time=round(
                    time.time() - start,
                    3
                ),

                backend=self.backend

            )

        except Exception as ex:

            logger.exception(ex)

            return AnalyticsResponse(

                success=False,

                question=question,

                answer="No data available for the requested query.",

                execution_time=0.0,

                backend=self.backend,

                error=str(ex)

            )

    # ------------------------------------------------------

    def execute(
        self,
        question: str,
        plan: ExecutionPlan
    ) -> str:

        metric = self.catalog["gold_sales"].metrics[
            plan.metric
        ]

        df = gold_data_service.get_table(
            metric.table
        )

        if df is None or df.empty:

            return "No data available for the requested query."

        # ==================================================
        # Revenue
        # ==================================================

        if plan.metric == "revenue":

            total = df[
                metric.column
            ].sum()

            return (
                f"Total Revenue : ₹{total:,.2f}"
            )

        # ==================================================
        # Customer
        # ==================================================

        if plan.metric == "customer":

            total = df[
                metric.column
            ].sum()

            return (
                f"Total Customers : {total:,}"
            )

        # ==================================================
        # Subscription
        # ==================================================

        if plan.metric == "subscription":

            # Active Subscriptions

            if (
                "active" in question.lower()
                and "status" in df.columns
            ):

                active = df[
                    df["status"].str.lower() == "active"
                ]

                if active.empty:

                    return "No data available for the requested query."

                value = active.iloc[0][
                    "total_subscriptions"
                ]

                return (
                    f"Active Subscriptions : {value:,}"
                )

            # Expired Subscriptions

            if (
                "expired" in question.lower()
                and "status" in df.columns
            ):

                expired = df[
                    df["status"].str.lower() == "expired"
                ]

                if expired.empty:

                    return "No data available for the requested query."

                value = expired.iloc[0][
                    "total_subscriptions"
                ]

                return (
                    f"Expired Subscriptions : {value:,}"
                )

            # Subscription Status

            if (
                "status" in question.lower()
                and "status" in df.columns
            ):

                return df.to_string(index=False)

            total = df[
                metric.column
            ].sum()

            return (
                f"Total Subscriptions : {total:,}"
            )
        

        # ==================================================
        # Product
        # ==================================================

        if plan.metric == "product":

            return f"""
## 📦 Product Summary

Total Products : {len(df):,}

Source : Enterprise Gold Layer
"""

        # ==================================================
        # Payment
        # ==================================================

        if plan.metric == "payment":

            return f"""
## 💳 Payment Summary

Total Payment Records : {len(df):,}

Source : Enterprise Gold Layer
"""

        # ==================================================
        # Support
        # ==================================================

        if plan.metric == "support":

            return f"""
## 🎧 Support Summary

Total Support Tickets : {len(df):,}

Source : Enterprise Gold Layer
"""

        # ==================================================
        # Dashboard
        # ==================================================

        if plan.metric == "dashboard":

            return f"""
# 📊 Executive Dashboard

Question
---------
{question}

Summary
-------
• Records Available : {len(df):,}

• Backend : Enterprise Gold Layer

• Status : Analytics Executed Successfully
"""

        # ==================================================
        # Customer 360
        # ==================================================

        if plan.metric == "customer360":

            return df.head(10).to_string(index=False)

        # ==================================================
        # Default
        # ==================================================

        return "No data available for the requested query."        