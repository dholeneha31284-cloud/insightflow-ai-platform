Sprint 4 – Databricks Workflows
Objective

Automate the Medallion Architecture pipeline by orchestrating Bronze, Silver, and Gold notebooks using Databricks Workflows.

Workflow Architecture
Enterprise Data
      │
      ▼
Bronze Ingestion
      │
      ▼
Silver Transformation
      │
      ▼
Gold Business Marts
      │
      ▼
Databricks Workflow
      │
      ▼
Scheduled Execution & Monitoring
Implementation

Created a Databricks Job named:

InsightFlow AI Pipeline

Configured three dependent tasks:

Task	Notebook	Depends On
Bronze Ingestion	01_batch_bronze_ingestion	None
Silver Transformation	03_silver_transformation	Bronze Ingestion
Gold Business Marts	05_gold_business_marts	Silver Transformation

A daily trigger was configured for automated execution.

Monitoring

Workflow execution was monitored using the Runs page, which provides:

Run Status
Execution Duration
Start & End Time
Run History
Task-level Execution Status

Implemented task dependency handling:

Bronze → Silver → Gold
If an upstream task fails, downstream tasks are skipped automatically.
AWS Equivalent
Databricks	AWS
Workflows	AWS Step Functions
Notebook Task	AWS Glue Job
Scheduler	Amazon EventBridge
Monitoring	Amazon CloudWatch
Outcome
Successfully created an automated Databricks Workflow.
Implemented sequential execution of Bronze, Silver, and Gold notebooks.
Validated successful workflow execution through the Runs page.
Configured scheduled execution and dependency management.
Learned enterprise orchestration and monitoring of ETL pipelines.