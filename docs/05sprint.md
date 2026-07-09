Sprint 5 – Snowflake Integration
Objective

Integrate the InsightFlow AI Platform with Snowflake by creating a cloud data warehouse, loading business datasets, validating the data, and preparing it for analytical queries.

Architecture
Enterprise Data Sources
        │
        ▼
Databricks Bronze
        │
        ▼
Databricks Silver
        │
        ▼
Databricks Gold
        │
        ▼
Snowflake Data Warehouse
        │
        ▼
Business Analytics

Note: In an enterprise environment, Gold tables are typically loaded into Snowflake using the Snowflake Spark Connector or COPY INTO from cloud object storage. Since this project uses Databricks Free Edition, which does not support these enterprise integrations, representative project datasets were loaded into Snowflake using the Snowsight Load Data wizard.

Technologies Used
Snowflake Trial Account
Snowsight UI
SQL
Databricks (Free Edition)
CSV Datasets
Implementation Steps
1. Created Compute Warehouse
CREATE OR REPLACE WAREHOUSE COMPUTE_WH
WITH
WAREHOUSE_SIZE='XSMALL'
AUTO_SUSPEND=60
AUTO_RESUME=TRUE;

Purpose:

Provides compute resources for SQL execution.
Automatically suspends after inactivity to optimize resource usage.
2. Created Database
CREATE DATABASE INSIGHTFLOW_AI;

Purpose:

Stores all project-related warehouse objects.
3. Created Schema
CREATE SCHEMA ANALYTICS;

Purpose:

Organizes business-ready analytical tables.
4. Selected Context
USE WAREHOUSE COMPUTE_WH;
USE DATABASE INSIGHTFLOW_AI;
USE SCHEMA ANALYTICS;
5. Created Gold Tables

Created the following tables:

CUSTOMERS_GOLD
PAYMENTS_GOLD
SUBSCRIPTIONS_GOLD
SUPPORT_TICKETS_GOLD

These tables represent the curated Gold layer for business reporting.

6. Loaded Data

Using Snowsight → Load Data:

Uploaded customers.csv
Uploaded payments.csv
Uploaded subscriptions.csv
Uploaded support_tickets.csv

During loading:

Snowflake mapped CSV columns to table columns.
Schema mismatches (e.g., PHONE, STATE) were corrected.
All records were successfully loaded.
7. Data Validation

Executed validation queries:

SELECT COUNT(*) FROM CUSTOMERS_GOLD;

SELECT COUNT(*) FROM PAYMENTS_GOLD;

SELECT COUNT(*) FROM SUBSCRIPTIONS_GOLD;

SELECT COUNT(*) FROM SUPPORT_TICKETS_GOLD;

Verified:

Successful data load
Correct row counts
Table accessibility
8. Business SQL Examples
Total Customers
SELECT COUNT(*) AS TOTAL_CUSTOMERS
FROM CUSTOMERS_GOLD;
Active Subscriptions
SELECT COUNT(*) AS ACTIVE_SUBSCRIPTIONS
FROM SUBSCRIPTIONS_GOLD
WHERE STATUS='Active';
Total Revenue
SELECT SUM(AMOUNT) AS TOTAL_REVENUE
FROM PAYMENTS_GOLD;
Revenue by Payment Method
SELECT
PAYMENT_METHOD,
SUM(AMOUNT) AS TOTAL_REVENUE
FROM PAYMENTS_GOLD
GROUP BY PAYMENT_METHOD
ORDER BY TOTAL_REVENUE DESC;
Support Tickets by Priority
SELECT
PRIORITY,
COUNT(*) AS TOTAL_TICKETS
FROM SUPPORT_TICKETS_GOLD
GROUP BY PRIORITY
ORDER BY TOTAL_TICKETS DESC;
Project Structure
INSIGHTFLOW-AI-PLATFORM/

data/
│
├── raw/
│
├── processed/
│
├── curated/
│
└── documents/

snowflake/

docs/
    05sprint.md
Enterprise Flow
Raw Data
     │
     ▼
Databricks Bronze
     │
     ▼
Databricks Silver
     │
     ▼
Databricks Gold
     │
     ▼
Snowflake Data Warehouse
     │
     ▼
Business Analytics
Challenges Faced
Databricks Free Edition does not support direct Snowflake Spark Connector integration.
DBFS root and Volumes are unavailable in the Free Edition.
Initial schema mismatch between CSV files and Snowflake tables (PHONE and STATE columns) was resolved by updating the table schema before loading.
Key Learnings
Snowflake warehouse architecture (Warehouse, Database, Schema, Tables)
Data loading using the Snowsight Load Data wizard
Schema validation and column mapping
SQL-based data verification
Analytical query execution on curated datasets
Understanding the difference between a proof-of-concept implementation (manual load) and a production implementation (automated connector or COPY INTO)
Sprint 5 Deliverables
✅ Snowflake Trial Environment configured
✅ Compute Warehouse created
✅ Database (INSIGHTFLOW_AI) created
✅ Schema (ANALYTICS) created
✅ Four Gold tables created
✅ Project datasets loaded successfully
✅ Data validated with SQL
✅ Business analytical queries implemented
✅ Snowflake integrated into the overall InsightFlow AI Platform architecture