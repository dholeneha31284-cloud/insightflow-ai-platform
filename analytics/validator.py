"""
Project : InsightFlow AI Platform
Module  : Analytics Validator

Description
-----------
Validates an execution plan before SQL generation.
"""

from dataclasses import dataclass

from analytics.analytics_planner import ExecutionPlan


# ============================================================
# Validation Result
# ============================================================

@dataclass
class ValidationResult:

    valid: bool

    message: str


# ============================================================
# Analytics Validator
# ============================================================

class AnalyticsValidator:

    def validate(self, plan: ExecutionPlan) -> ValidationResult:

        if not plan.valid:
            return ValidationResult(
                False,
                "Invalid execution plan."
            )

        if plan.table is None:
            return ValidationResult(
                False,
                "Gold table not found."
            )

        if plan.metric is None:
            return ValidationResult(
                False,
                "Metric not identified."
            )

        if plan.aggregation is None:
            return ValidationResult(
                False,
                "Aggregation missing."
            )

        return ValidationResult(
            True,
            "Validation successful."
        )