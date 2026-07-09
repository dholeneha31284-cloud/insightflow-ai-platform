Sprint 6 Documentation
Objective

Implement Databricks Genie to enable natural language analytics on curated Gold datasets.

Architecture
Enterprise Data Sources
        │
        ▼
Bronze Layer
        │
        ▼
Silver Layer
        │
        ▼
Gold Layer
        │
        ▼
Databricks Genie
        │
        ▼
Natural Language Analytics
Implementation
Created Genie Space.
Connected Gold schema.
Added:
gold_customers
gold_payments
gold_subscriptions
gold_support_tickets
Enabled conversational analytics.
Sample Questions
How many customers do we have?
Show customers by state.
Total revenue.
Active subscriptions.
Open support tickets.
Key Observation

Genie only answers based on available schema metadata. If a requested attribute (e.g., payment_method) is not present in the dataset, Genie reports that the information is unavailable instead of generating an unsupported answer.

Skills Demonstrated
Databricks Genie
AI-assisted SQL generation
Semantic data exploration
Conversational analytics
Gold-layer data consumption
Interview Question

Q. Why should Genie query Gold tables instead of Bronze or Silver?

Answer:
Gold tables contain curated, validated, and business-ready data. Querying Bronze or Silver layers can expose incomplete or intermediate data, whereas Gold provides consistent metrics suitable for business reporting.

Sprint 6 Status
✅ Genie Space created
✅ Gold tables connected
✅ Natural language queries tested
✅ AI analytics demonstrated
✅ Sprint documentation completed