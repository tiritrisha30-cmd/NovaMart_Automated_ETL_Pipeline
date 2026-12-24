# NovaMart – ETL Pipeline Architecture

**Day 04 Hackathon** | Python · Pandas · MySQL

## 1. Pipeline Architecture

![ETL Pipeline Architecture](day4_architecture.pdf)

The pipeline extracts and profiles CSV files, validates and transforms sales data, loads it into MySQL, and generates reconciliation and quality reports.

**Flow:** CSV → Extract → Validate → Transform → Load → Monitor → Report

## 2. Database Architecture

The MySQL database `NovaMart_ETL_DB` contains seven tables:

| Table | Purpose |
|---|---|
| customers | Customer master data |
| products | Product master data |
| stores | Store master data |
| sales | Validated sales records |
| sales_staging | Incoming sales data |
| rejected_records | Invalid rows and rejection reasons |
| etl_run_log | Run status, counts and errors |

The sales table links to customer, product and store master data. A unique `order_id` prevents duplicate sales records.

## 3. Monitoring and Recovery

Each run tracks its ID, status, timestamps and row counts. Reconciliation checks sales totals and duplicates, while staging and safe reruns support recovery from failures.

## 4. Architecture Diagrams

- [Pipeline architecture](day4_architecture.pdf)
- [Database schema](database_schema_04.webp)
