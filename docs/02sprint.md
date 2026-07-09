Sprint 2 Documentation – Silver Layer Transformation

Project: InsightFlow AI Platform

Sprint: Sprint 2 – Silver Layer Transformation



Sprint Objective

The objective of Sprint 2 was to transform raw Bronze Delta tables into clean, standardized, analytics-ready Silver Delta tables by applying enterprise ETL rules and data quality transformations.

The Silver layer serves as the trusted source for downstream analytics, reporting, machine learning, and AI applications.

Architecture
Enterprise Data Sources
        │
        ▼
Unity Catalog Volume
        │
        ▼
Bronze Delta
(Raw Data)
        │
        ▼
Silver Delta
(Cleansed & Standardized Data)
AWS Equivalent
Databricks	AWS Equivalent
Bronze Delta	Raw S3 Layer
Silver Delta	AWS Glue ETL Output
Databricks Notebook	AWS Glue Job
Unity Catalog	AWS Glue Catalog
Delta Table	Parquet Table
Input Tables

The following Bronze tables were used as source data.

bronze_customers
bronze_products
bronze_subscriptions
bronze_payments
bronze_support_tickets
bronze_application_logs
bronze_api_response
Output Tables

Created the following Silver tables.

silver_customers
silver_products
silver_subscriptions
silver_payments
silver_support_tickets
silver_application_logs
silver_api_response
Transformation Rules
Customers

Applied the following transformations:

Removed duplicate customer records.
Removed records with null customer IDs.
Standardized customer names using proper case.
Converted email addresses to lowercase.
Trimmed whitespace from string columns.
Converted signup_date to Date type.
Products

Applied the following transformations:

Removed duplicate products.
Removed records with null product IDs.
Standardized product names.
Standardized category names.
Converted monthly_price to numeric type.
Filtered invalid prices (≤ 0).
Subscriptions

Applied the following transformations:

Removed duplicate subscriptions.
Standardized subscription status.
Converted start_date to Date.
Converted end_date to Date.
Payments

Applied the following transformations:

Removed duplicate payment records.
Converted amount to numeric type.
Standardized payment status.
Converted payment_date to Date.
Support Tickets

Applied the following transformations:

Removed duplicate tickets.
Standardized issue type.
Standardized priority.
Standardized ticket status.
Converted created_date to Date.
Application Logs

Applied the following transformations:

Removed duplicate log records.
Standardized log level to uppercase.
Converted timestamp to Timestamp datatype.
API Response

Applied the following transformations:

Removed duplicate customer records.
Standardized subscription status.
Standardized plan names.
Converted last_login to Timestamp datatype.
Data Quality Improvements

The Silver layer ensures that data is clean before it is used by downstream systems.

Implemented:

Duplicate Removal
Null Handling
String Standardization
Date Conversion
Timestamp Conversion
Numeric Type Casting
Business Rule Validation
Data Engineering Concepts Covered
ETL

Extract

Read Bronze Delta tables.

Transform

Applied cleansing, standardization, type conversion, and validation.

Load

Stored transformed data into Silver Delta tables.

Data Cleansing

Implemented:

TRIM
LOWER
INITCAP
CAST
TO_DATE
TO_TIMESTAMP
DROP DUPLICATES
NULL FILTERING
Delta Lake

Used Delta format for all Silver tables.

Benefits:

ACID Transactions
Schema Enforcement
Time Travel (available for future demonstrations)
Efficient Reads
Reliable Updates
Silver Layer Design
Bronze
(Raw Data)
      │
      ▼
Duplicate Removal
      │
      ▼
Null Validation
      │
      ▼
Data Standardization
      │
      ▼
Type Conversion
      │
      ▼
Business Rule Validation
      │
      ▼
Silver Delta
Deliverables

Completed:

Silver Customer Table
Silver Product Table
Silver Subscription Table
Silver Payment Table
Silver Support Ticket Table
Silver Application Log Table
Silver API Response Table
Validation Performed

Verified:

Silver tables successfully created.
Record counts matched expectations.
Table schemas validated.
Data types converted correctly.
Duplicate records removed.
Invalid records filtered.
Repository Updated
notebooks/

00_environment_check.py

01_bronze_ingestion.py

02_data_quality_framework.py

02_silver_transformation.py
Sprint Outcome

Successfully transformed enterprise Bronze Delta tables into trusted Silver Delta tables using PySpark ETL.

The Silver layer now contains standardized, validated, and analytics-ready datasets that can be consumed by reporting tools, AI applications, and downstream data warehouse processes.