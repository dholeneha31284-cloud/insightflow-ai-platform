Sprint 4 Documentation – Gold Layer (Business Data Marts)

Project: InsightFlow AI Platform

Sprint: Sprint 4 – Gold Layer

Technology: Databricks • Delta Lake • PySpark • Unity Catalog

Sprint Objective

The objective of the Gold Layer is to convert clean operational data from the Silver layer into business-ready analytical datasets.

Unlike Bronze and Silver, Gold is designed for:

Business Intelligence
Executive Reporting
Power BI
Snowflake
Databricks Genie
AI Applications
RAG Pipelines
Medallion Architecture
Enterprise Data Sources
        │
        ▼
Bronze Layer
(Raw Data)
        │
        ▼
Silver Layer
(Cleansed & Standardized Data)
        │
        ▼
Gold Layer
(Business Data Marts)
Why Gold Layer?

Bronze stores raw data.

Silver stores clean data.

Gold stores business insights.

Instead of querying five different tables, business users query one optimized Gold table.

Input Tables

The following Silver tables were used.

silver_customers

silver_products

silver_subscriptions

silver_payments

silver_support_tickets
Gold Data Marts Created
gold_customer_360

gold_revenue_mart

gold_subscription_mart

gold_product_mart

gold_support_mart

gold_executive_dashboard
Gold Mart 1
Customer 360
Purpose

Provides a complete 360-degree view of every customer.

Source Tables
Customers

Subscriptions

Products

Payments

Support Tickets
Business Logic

Joined

Customer

↓

Subscription

↓

Product

↓

Payment

↓

Support
Output

One row contains

Customer Details

Product

Subscription

Payment

Support Ticket

Example

Customer	Product	Subscription	Payment	Ticket
Business Questions
Which product is each customer using?
Has the customer paid?
Does the customer have open support tickets?
Which customers generate the highest revenue?
Gold Mart 2
Revenue Mart

Purpose

Finance reporting.

Source
silver_payments
KPIs

Calculated

Total Revenue
Average Payment
Highest Payment
Lowest Payment
Total Transactions

Grouped By

Payment Status
Business Questions
Monthly Revenue?
Successful Payments?
Failed Payments?
Refund Amount?
Gold Mart 3
Subscription Mart

Purpose

Subscription analytics.

Source
silver_subscriptions
KPIs

Grouped By

Subscription Status

Metrics

Active
Cancelled
Expired
Paused
Business Questions
Active subscribers?
Churn rate?
Cancellation percentage?
Gold Mart 4
Product Mart

Purpose

Product analytics.

Source
silver_products
KPIs

Grouped By

Category

Calculated

Product Count
Average Price
Highest Price
Lowest Price
Business Questions
Highest priced category?
Cheapest products?
Product portfolio distribution?
Gold Mart 5
Support Mart

Purpose

Customer support analytics.

Source
silver_support_tickets
KPIs

Grouped By

Priority

Status

Metrics

Open Tickets
Closed Tickets
Resolved Tickets
Business Questions
High priority open tickets?
Ticket backlog?
Resolution status?
Gold Mart 6
Executive Dashboard

Purpose

Executive KPI dashboard.

KPIs

Calculated

Total Customers

Total Subscriptions

Total Payments

Total Products

Total Support Tickets

Total Revenue
Business Questions
Total customers?
Revenue?
Products?
Tickets?
Overall business health?
Enterprise ETL Flow

The Customer 360 table was created using the following enterprise ETL process.

Read Silver Tables

        │

        ▼

Join Tables

        │

        ▼

Validate Data

        │

        ▼

Validate Schema

        │

        ▼

Validate Record Count

        │

        ▼

Write Gold Delta Table

This approach prevents writing incorrect or duplicate data into the Gold layer.

Why Validate Before Writing?

Before writing a Gold table we performed:

1. Join Validation

Verified all joins returned expected business records.

2. Schema Validation

Verified

No duplicate columns
Correct datatypes
Business-friendly column names
3. Record Count Validation

Verified joins did not accidentally duplicate or lose records.

4. Write Validation

Only after successful validation was the Gold Delta table written.

Delta Tables Created
gold_customer_360

gold_revenue_mart

gold_subscription_mart

gold_product_mart

gold_support_mart

gold_executive_dashboard
Why Business Marts?

Business users should not perform joins across multiple operational tables.

Instead

Customers

Payments

Products

Subscriptions

Support

becomes

Customer 360

One optimized table.

Benefits

Faster dashboards
Simpler SQL
Better performance
Reduced duplication
Easier AI consumption
Data Engineering Concepts Covered
Star Schema Thinking

Rather than exposing normalized operational tables, Gold exposes business-focused marts optimized for analytics.

Aggregation

Used

COUNT
SUM
AVG
MAX
MIN

to generate KPIs.

Joins

Implemented

Left Join
Multi-table Join

to build Customer 360.

Delta Lake

All Gold marts were stored as Delta tables.

Benefits

ACID Transactions
Fast Reads
Schema Enforcement
Time Travel
Optimized Storage
Business Consumers
Consumer	Gold Table
Power BI	Executive Dashboard
Snowflake	Revenue Mart
Databricks Genie	Customer 360
AI Agent	Customer 360
Finance Team	Revenue Mart
Product Team	Subscription Mart
Support Team	Support Mart
Validation Performed

Verified

Gold tables successfully created.
Business joins validated.
Schemas inspected before writing.
Record counts checked.
Business KPIs generated correctly.
Repository
notebooks/

00_environment_check

01_batch_bronze_ingestion

02_autoloader_ingestion

03_data_quality_framework

04_silver_transformation

05_gold_business_marts
Sprint Deliverables

Completed

Customer 360 Mart
Revenue Mart
Subscription Mart
Product Mart
Support Mart
Executive Dashboard
Gold Delta Tables