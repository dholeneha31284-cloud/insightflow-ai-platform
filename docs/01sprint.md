Sprint 1 Documentation – AWS/Databricks Data Lake Foundation

Project: InsightFlow AI Platform

Sprint: Sprint 1 – Data Lake Foundation & Bronze Ingestion



Sprint Objective

The objective of Sprint 1 was to establish the foundation of the enterprise data platform by creating the project structure, generating enterprise datasets, configuring the Databricks Lakehouse environment, ingesting raw datasets into the Bronze layer, and implementing an initial Data Quality Framework.

This sprint corresponds to the ingestion layer of a modern Medallion Architecture.

Architecture Implemented
Enterprise Data Sources
(CSV | JSON | PDF)
          │
          ▼
Unity Catalog Volume
(enterprise_raw_files)
          │
          ▼
PySpark Ingestion
          │
          ▼
Bronze Delta Tables
          │
          ▼
Data Quality Framework
AWS Equivalent Architecture
Databricks	AWS Equivalent
Unity Catalog Volume	Amazon S3
Unity Catalog	AWS Glue Catalog
PySpark Notebook	AWS Glue ETL Job
Serverless Compute	Amazon EMR
Bronze Delta Tables	Raw Parquet Layer on S3
Databricks Workflows	AWS Step Functions
Project Structure
insightflow-ai-platform/

│
├── notebooks/
│   ├── 00_environment_check.py
│   ├── 01_bronze_ingestion.py
│   └── 02_data_quality_framework.py
│
├── data/
│   ├── raw/
│   ├── documents/
│   ├── processed/
│   └── curated/
│
├── scripts/
│   ├── generate_data.py
│   └── generate_documents.py
│
├── config/
├── utils/
├── tests/
├── docs/
├── requirements.txt
└── README.md
Enterprise Datasets Generated
Structured Data
Dataset	Records
customers.csv	10,000
products.csv	200
subscriptions.csv	25,000
payments.csv	75,000
support_tickets.csv	8,000
Semi-Structured Data
Dataset	Records
application_logs.json	50,000
api_response.json	10,000
Documents
Refund Policy.pdf
Subscription Guide.pdf
FAQ.pdf

These documents will be used in Sprint 4 (RAG Pipeline).

Databricks Environment Setup

Created:

Catalog

insightflow_ai

Schemas

bronze
silver
gold
common

Volume

enterprise_raw_files

Uploaded all datasets into the managed Unity Catalog Volume.

Bronze Layer Implementation

Implemented generic ingestion framework instead of repetitive code.

CSV Datasets Loaded
bronze_customers
bronze_products
bronze_subscriptions
bronze_payments
bronze_support_tickets
JSON Datasets Loaded
bronze_application_logs
bronze_api_response
Metadata Added

Every Bronze table includes ingestion metadata.

Column	Purpose
ingestion_timestamp	Timestamp when record was loaded
source_file	Source file path from Unity Catalog metadata

This supports:

Data Lineage
Auditing
Debugging
Regulatory Compliance
Challenges Faced
1. Unity Catalog

Issue

input_file_name() not supported

Solution

Replaced with

col("_metadata.file_path")
2. JSON Loading

Issue

Generated JSON was stored as a JSON array.

Databricks expected JSON Lines for default ingestion.

Solution

Used

.option("multiline", "true")

while reading JSON.

Future enhancement:

Generate NDJSON (JSON Lines) directly for streaming ingestion.

3. Unity Catalog Restrictions

Some legacy Spark functions are not supported in Unity Catalog.

Updated implementation using Unity Catalog-compatible APIs.

Data Quality Framework

Implemented validations before promoting data to Silver.

Checks performed:

Record Count Validation
Duplicate Detection
Mandatory Column Validation
Null Value Validation
Schema Validation
Sample Data Verification

This ensures only trusted data progresses to downstream layers.

Design Decisions

Instead of writing separate ingestion code for every dataset,

Implemented a reusable configuration-driven framework.

Example:

datasets = {
    "customers": "customers.csv",
    "products": "products.csv",
    ...
}

Benefits:

Reduced code duplication
Easier maintenance
Easier onboarding of new datasets
Production-ready approach
Medallion Architecture
Raw Files
        │
        ▼
Bronze
(Raw Delta Tables)
        │
        ▼
Silver
(Cleansed Data)
        │
        ▼
Gold
(Business Ready)

Sprint 1 completed the Bronze layer.

Concepts Learned
Databricks
Unity Catalog
Catalog
Schema
Volume
Delta Tables
Managed Storage
Serverless Compute
PySpark
Reading CSV
Reading JSON
Delta Write
Metadata Columns
Configuration-driven ingestion
DataFrame API
Data Engineering
Medallion Architecture
Bronze Layer
Data Lineage
Data Quality
Metadata Management
Enterprise File Organization
Deliverables
Enterprise Project Structure
Synthetic Enterprise Datasets
PDF Knowledge Base
Unity Catalog Setup
Managed Volume
Bronze Ingestion Framework
Bronze Delta Tables
Data Quality Framework
Sprint Documentation
Repository Updated
notebooks/

00_environment_check.py

01_bronze_ingestion.py

02_data_quality_framework.py
Sprint Outcome

Successfully established the foundational layer of the InsightFlow AI Platform by ingesting structured and semi-structured enterprise datasets into the Bronze layer using Databricks, preserving raw data with ingestion metadata, and validating data quality before downstream processing.

This provides a scalable, governed, and production-oriented data lake foundation for the subsequent Silver, Gold, Snowflake, and AI/RAG components.