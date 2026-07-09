"""
Project : InsightFlow AI Platform
Module  : Analytics Planner

Description
-----------
Maps parsed intents to the correct
Gold table and execution plan.
"""

from dataclasses import dataclass
from typing import Optional

from analytics.intent_parser import Intent
from analytics.metadata import CATALOG


# ============================================================
# Execution Plan
# ============================================================

@dataclass
class ExecutionPlan:

    table: Optional[str] = None

    metric: Optional[str] = None

    dimension: Optional[str] = None

    aggregation: Optional[str] = None

    valid: bool = False

    reason: str = ""


# ============================================================
# Analytics Planner
# ============================================================

class AnalyticsPlanner:

    def __init__(self):

        self.catalog = CATALOG

    def create_plan(self, intent: Intent) -> ExecutionPlan:

        plan = ExecutionPlan()

        if intent.route != "analytics":

            plan.reason = "Unsupported route"

            return plan

        # Search every Gold table
        for table_name, table in self.catalog.items():

            if intent.metric in table.metrics:

                plan.table = table_name

                plan.metric = intent.metric

                plan.dimension = intent.dimension

                plan.aggregation = intent.aggregation

                plan.valid = True

                plan.reason = "Execution plan created"

                return plan

        plan.reason = "Metric not found"

        return plan