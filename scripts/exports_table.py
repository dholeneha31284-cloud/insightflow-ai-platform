"""
Sprint 5 - Export Databricks Silver & Gold Tables

Purpose:
--------
Exports Silver and Gold Delta tables from Databricks
to local CSV files for Snowflake ingestion.

Output:
-------
data/
│
├── processed/
│     ├── silver_customers.csv
│     ├── silver_payments.csv
│     ├── silver_products.csv
│     ├── silver_subscriptions.csv
│     ├── silver_support_tickets.csv
│     ├── silver_application_logs.csv
│     └── silver_api_response.csv
│
└── curated/
      ├── gold_customers.csv
      ├── gold_payments.csv
      ├── gold_products.csv
      ├── gold_subscriptions.csv
      └── gold_support_summary.csv
"""

from pathlib import Path
import pandas as pd

# -----------------------------------------------------------------------------
# Project folders
# -----------------------------------------------------------------------------

PROJECT_ROOT = Path.cwd().parent

PROCESSED_PATH = PROJECT_ROOT / "data" / "processed"
CURATED_PATH = PROJECT_ROOT / "data" / "curated"

PROCESSED_PATH.mkdir(parents=True, exist_ok=True)
CURATED_PATH.mkdir(parents=True, exist_ok=True)

# -----------------------------------------------------------------------------
# Silver Tables
# -----------------------------------------------------------------------------

silver_tables = [
    "silver_customers",
    "silver_payments",
    "silver_products",
    "silver_subscriptions",
    "silver_support_tickets",
    "silver_application_logs",
    "silver_api_response"
]

# -----------------------------------------------------------------------------
# Gold Tables
# -----------------------------------------------------------------------------

gold_tables = [
    "gold_customers",
    "gold_payments",
    "gold_products",
    "gold_subscriptions",
    "gold_support_summary"
]

# -----------------------------------------------------------------------------
# Export Silver
# -----------------------------------------------------------------------------

for table in silver_tables:

    print(f"Exporting {table}")

    df = spark.table(f"insightflow_ai.silver.{table}")

    pdf = df.toPandas()

    output_file = PROCESSED_PATH / f"{table}.csv"

    pdf.to_csv(output_file, index=False)

    print(f"Saved -> {output_file}")

# -----------------------------------------------------------------------------
# Export Gold
# -----------------------------------------------------------------------------

for table in gold_tables:

    print(f"Exporting {table}")

    df = spark.table(f"insightflow_ai.gold.{table}")

    pdf = df.toPandas()

    output_file = CURATED_PATH / f"{table}.csv"

    pdf.to_csv(output_file, index=False)

    print(f"Saved -> {output_file}")

print("\nExport Completed Successfully")