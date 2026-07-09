

"""
Project : InsightFlow AI Platform
Notebook: 02_Silver_Transformation

Purpose
-------
Transform Bronze Delta tables into clean Silver Delta tables.

AWS Equivalent
--------------
Bronze Delta      -> Raw S3 + Glue Catalog
Silver Delta      -> AWS Glue ETL Output
Notebook          -> Glue Job
"""

from pyspark.sql import functions as F

CATALOG = "insightflow_ai"

BRONZE = "bronze"
SILVER = "silver"
Customers
customers = (
    spark.table(f"{CATALOG}.{BRONZE}.bronze_customers")
    .dropDuplicates(["customer_id"])
    .filter(F.col("customer_id").isNotNull())
    .withColumn("customer_name", F.initcap(F.trim("customer_name")))
    .withColumn("email", F.lower(F.trim("email")))
    .withColumn("city", F.initcap(F.trim("city")))
    .withColumn("state", F.initcap(F.trim("state")))
    .withColumn("signup_date", F.to_date("signup_date"))
)

customers.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable(f"{CATALOG}.{SILVER}.silver_customers")
Products
products = (
    spark.table(f"{CATALOG}.{BRONZE}.bronze_products")
    .dropDuplicates(["product_id"])
    .filter(F.col("product_id").isNotNull())
    .withColumn("product_name", F.initcap(F.trim("product_name")))
    .withColumn("category", F.initcap(F.trim("category")))
    .withColumn("monthly_price", F.col("monthly_price").cast("double"))
    .filter(F.col("monthly_price") > 0)
)

products.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable(f"{CATALOG}.{SILVER}.silver_products")
Subscriptions
subscriptions = (
    spark.table(f"{CATALOG}.{BRONZE}.bronze_subscriptions")
    .dropDuplicates(["subscription_id"])
    .filter(F.col("subscription_id").isNotNull())
    .withColumn("status", F.initcap(F.trim("status")))
    .withColumn("start_date", F.to_date("start_date"))
    .withColumn("end_date", F.to_date("end_date"))
)

subscriptions.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable(f"{CATALOG}.{SILVER}.silver_subscriptions")
Payments
payments = (
    spark.table(f"{CATALOG}.{BRONZE}.bronze_payments")
    .dropDuplicates(["payment_id"])
    .filter(F.col("payment_id").isNotNull())
    .withColumn("amount", F.col("amount").cast("double"))
    .withColumn("payment_status", F.initcap(F.trim("payment_status")))
    .withColumn("payment_date", F.to_date("payment_date"))
)

payments.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable(f"{CATALOG}.{SILVER}.silver_payments")
Support Tickets
support = (
    spark.table(f"{CATALOG}.{BRONZE}.bronze_support_tickets")
    .dropDuplicates(["ticket_id"])
    .filter(F.col("ticket_id").isNotNull())
    .withColumn("issue_type", F.initcap(F.trim("issue_type")))
    .withColumn("priority", F.initcap(F.trim("priority")))
    .withColumn("status", F.initcap(F.trim("status")))
    .withColumn("created_date", F.to_date("created_date"))
)

support.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable(f"{CATALOG}.{SILVER}.silver_support_tickets")
Application Logs
logs = (
    spark.table(f"{CATALOG}.{BRONZE}.bronze_application_logs")
    .dropDuplicates(["log_id"])
    .filter(F.col("log_id").isNotNull())
    .withColumn("level", F.upper(F.trim("level")))
    .withColumn("timestamp", F.to_timestamp("timestamp"))
)

logs.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable(f"{CATALOG}.{SILVER}.silver_application_logs")
API Response
api = (
    spark.table(f"{CATALOG}.{BRONZE}.bronze_api_response")
    .dropDuplicates(["customer_id"])
    .filter(F.col("customer_id").isNotNull())
    .withColumn("subscription_status", F.initcap(F.trim("subscription_status")))
    .withColumn("plan", F.initcap(F.trim("plan")))
    .withColumn("last_login", F.to_timestamp("last_login"))
)

api.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable(f"{CATALOG}.{SILVER}.silver_api_response")
Verification
spark.sql("""
SHOW TABLES IN insightflow_ai.silver
""").show(truncate=False)

tables = [
    "silver_customers",
    "silver_products",
    "silver_subscriptions",
    "silver_payments",
    "silver_support_tickets",
    "silver_application_logs",
    "silver_api_response"
]

for table in tables:

    count = spark.sql(
        f"SELECT COUNT(*) AS cnt FROM insightflow_ai.silver.{table}"
    ).collect()[0]["cnt"]

    print(f"{table:<35} {count}")