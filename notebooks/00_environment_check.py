"""
Notebook: 00_environment_check

Purpose:
Validate the Databricks environment before starting the ingestion pipeline.

AWS Equivalent:
- Verifying AWS Glue environment
- Checking S3 access
- Verifying Glue Catalog connectivity
"""

# Spark Version
print(f"Spark Version: {spark.version}")

# List root locations
display(dbutils.fs.ls("/"))

# Available catalogs
spark.sql("SHOW CATALOGS").show(truncate=False)

# Available schemas
spark.sql("SHOW SCHEMAS IN insightflow_ai").show(truncate=False)

# Available volumes
spark.sql("SHOW VOLUMES IN insightflow_ai.bronze").show(truncate=False)