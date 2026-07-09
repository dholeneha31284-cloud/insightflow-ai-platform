"""
Project: InsightFlow AI Platform
Notebook: 01_Bronze_Ingestion.py

Purpose:
--------
Load enterprise raw datasets from Unity Catalog Volume into
Bronze Delta Tables.

Source:
-------
CSV
JSON

Target:
-------
Delta Bronze Tables

AWS Equivalent:
---------------
Amazon S3          -> Databricks Volume
AWS Glue Job       -> Databricks Notebook
Glue Catalog       -> Unity Catalog
Raw Parquet Layer  -> Bronze Delta Layer
"""

from pyspark.sql.functions import current_timestamp, col

# ============================================================
# Configuration
# ============================================================

CATALOG = "insightflow_ai"
SCHEMA = "bronze"

RAW_PATH = "/Volumes/insightflow_ai/bronze/enterprise_raw_files"

spark.sql(f"USE CATALOG {CATALOG}")
spark.sql(f"USE SCHEMA {SCHEMA}")

# ============================================================
# CSV Datasets
# ============================================================

csv_datasets = {
    "customers": "customers.csv",
    "products": "products.csv",
    "subscriptions": "subscriptions.csv",
    "payments": "payments.csv",
    "support_tickets": "support_tickets.csv"
}

print("=" * 80)
print("Loading CSV Files")
print("=" * 80)

for table_name, file_name in csv_datasets.items():

    print(f"\nLoading {file_name}")

    df = (
        spark.read
        .format("csv")
        .option("header", "true")
        .load(f"{RAW_PATH}/{file_name}")
        .withColumn("ingestion_timestamp", current_timestamp())
        .withColumn("source_file", col("_metadata.file_path"))
    )

    (
        df.write
        .format("delta")
        .mode("overwrite")
        .saveAsTable(f"{CATALOG}.{SCHEMA}.bronze_{table_name}")
    )

    print(f"Created bronze_{table_name}")

# ============================================================
# JSON Datasets
# ============================================================

json_datasets = {
    "application_logs": "application_logs.json",
    "api_response": "api_response.json"
}

print("\n")
print("=" * 80)
print("Loading JSON Files")
print("=" * 80)

for table_name, file_name in json_datasets.items():

    print(f"\nLoading {file_name}")

    df = (
        spark.read
        .option("multiline", "true")
        .json(f"{RAW_PATH}/{file_name}")
        .withColumn("ingestion_timestamp", current_timestamp())
        .withColumn("source_file", col("_metadata.file_path"))
    )

    (
        df.write
        .format("delta")
        .mode("overwrite")
        .saveAsTable(f"{CATALOG}.{SCHEMA}.bronze_{table_name}")
    )

    print(f"Created bronze_{table_name}")

# ============================================================
# Verification
# ============================================================

print("\n")
print("=" * 80)
print("Bronze Tables")
print("=" * 80)

spark.sql(f"""
SHOW TABLES IN {CATALOG}.{SCHEMA}
""").show(truncate=False)

print("\n")
print("=" * 80)
print("Record Counts")
print("=" * 80)

tables = [
    "bronze_customers",
    "bronze_products",
    "bronze_subscriptions",
    "bronze_payments",
    "bronze_support_tickets",
    "bronze_application_logs",
    "bronze_api_response"
]

for table in tables:

    count = spark.sql(
        f"SELECT COUNT(*) AS cnt FROM {CATALOG}.{SCHEMA}.{table}"
    ).collect()[0]["cnt"]

    print(f"{table:<35} {count:>10}")

print("\n")
print("=" * 80)
print("Bronze Ingestion Completed Successfully")
print("=" * 80)