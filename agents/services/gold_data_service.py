"""
Project : InsightFlow AI Platform
Module  : Gold Data Service

Author  : Dr. Neha Dhole

Description
-----------
Enterprise Gold Layer Service.

Responsibilities
----------------
1. Load all Gold CSV tables
2. Cache them in memory
3. Return DataFrames
4. Prevent repeated disk reads
"""

from pathlib import Path
import logging

import pandas as pd

logger = logging.getLogger(__name__)


class GoldDataService:
    """
    Enterprise Gold Layer Service.
    """

    DATA_DIRECTORY = (
        Path(__file__)
        .resolve()
        .parents[2]
        / "data"
        / "curated"
    )

    TABLES = {

        "business_dashboard":
            "gold_business_dashboard.csv",

        "customer_360":
            "gold_customer_360.csv",

        "customer_analytics":
            "gold_customer_analytics.csv",

        "executive_dashboard":
            "gold_executive_dashboard.csv",

        "payment_summary":
            "gold_payment_summary.csv",

        "product_mart":
            "gold_product_mart.csv",

        "product_performance":
            "gold_product_performance.csv",

        "revenue_mart":
            "gold_revenue_mart.csv",

        "subscription_mart":
            "gold_subscription_mart.csv",

        "subscription_summary":
            "gold_subscription_summary.csv",

        "support_analytics":
            "gold_support_analytics.csv",

        "support_mart":
            "gold_support_mart.csv"

    }

    def __init__(self):

        logger.info(
            "Initializing Gold Data Service..."
        )

        self.tables = {}

        self.load_tables()

    # --------------------------------------------------

    def load_tables(self):

        for name, filename in self.TABLES.items():

            path = self.DATA_DIRECTORY / filename

            try:

                dataframe = pd.read_csv(path)

                self.tables[name] = dataframe

                logger.info(

                    "%s loaded (%d rows)",

                    filename,

                    len(dataframe)

                )

            except FileNotFoundError:

                logger.warning(

                    "%s not found.",

                    filename

                )

            except Exception:

                logger.exception(

                    "Unable to load %s",

                    filename

                )

    # --------------------------------------------------

    def get_table(
        self,
        table_name: str
    ):

        return self.tables.get(table_name)

    # --------------------------------------------------

    def list_tables(self):

        return list(
            self.tables.keys()
        )

    # --------------------------------------------------

    def exists(
        self,
        table_name: str
    ) -> bool:

        return table_name in self.tables


# ------------------------------------------------------
# Singleton
# ------------------------------------------------------

gold_data_service = GoldDataService()