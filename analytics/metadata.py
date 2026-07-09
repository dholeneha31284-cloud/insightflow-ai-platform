"""
Project : InsightFlow AI Platform
Module  : Analytics Metadata Catalog

Description
-----------
Enterprise metadata catalog describing the Gold Layer.
"""

from dataclasses import dataclass, field
from typing import Dict


# ==========================================================
# Metric
# ==========================================================

@dataclass
class Metric:

    name: str

    table: str

    column: str

    aggregation: str

    description: str


# ==========================================================
# Dimension
# ==========================================================

@dataclass
class Dimension:

    name: str

    column: str

    description: str


# ==========================================================
# Gold Table
# ==========================================================

@dataclass
class GoldTable:

    name: str

    description: str

    metrics: Dict[str, Metric] = field(default_factory=dict)

    dimensions: Dict[str, Dimension] = field(default_factory=dict)


# ==========================================================
# Enterprise Metadata Catalog
# ==========================================================

CATALOG = {

    "gold_sales": GoldTable(

        name="gold_sales",

        description="Enterprise Gold Layer",

        metrics={

            # ---------------------------------------------
            # Revenue
            # ---------------------------------------------

            "revenue": Metric(

                name="revenue",

                table="revenue_mart",

                column="total_revenue",

                aggregation="SUM",

                description="Total Revenue"

            ),

            # ---------------------------------------------
            # Customer
            # ---------------------------------------------

            "customer": Metric(

                name="customer",

                table="customer_analytics",

                column="total_customers",

                aggregation="SUM",

                description="Total Customers"

            ),

            # ---------------------------------------------
            # Product
            # ---------------------------------------------

            "product": Metric(

                name="product",

                table="product_mart",

                column="product_name",

                aggregation="COUNT",

                description="Products"

            ),

            # ---------------------------------------------
            # Payment
            # ---------------------------------------------

            "payment": Metric(

                name="payment",

                table="payment_summary",

                column="payment_amount",

                aggregation="SUM",

                description="Payments"

            ),

            # ---------------------------------------------
            # Subscription
            # ---------------------------------------------

            "subscription": Metric(

                name="subscription",

                table="subscription_summary",

                column="total_subscriptions",

                aggregation="SUM",

                description="Subscriptions"

            ),

            # ---------------------------------------------
            # Support
            # ---------------------------------------------

            "support": Metric(

                name="support",

                table="support_analytics",

                column="ticket_id",

                aggregation="COUNT",

                description="Support Tickets"

            ),

            # ---------------------------------------------
            # Dashboard
            # ---------------------------------------------

            "dashboard": Metric(

                name="dashboard",

                table="business_dashboard",

                column="dashboard",

                aggregation="COUNT",

                description="Business Dashboard"

            ),

            # ---------------------------------------------
            # Customer 360
            # ---------------------------------------------

            "customer360": Metric(

                name="customer360",

                table="customer_360",

                column="customer_id",

                aggregation="COUNT",

                description="Customer 360"

            )

        },

        dimensions={

            "month": Dimension(

                name="month",

                column="month",

                description="Month"

            ),

            "customer": Dimension(

                name="customer",

                column="customer_name",

                description="Customer"

            ),

            "product": Dimension(

                name="product",

                column="product_name",

                description="Product"

            ),

            "region": Dimension(

                name="region",

                column="region",

                description="Region"

            ),

            "status": Dimension(

                name="status",

                column="status",

                description="Status"

            )

        }

    )

}