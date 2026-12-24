
# Incident Report – INC_01: Missing Required Field

## 1. Incident Information

- Incident ID: INC_01
- Incident Name: Missing Required Field
- Category: Data Quality Issue
- Severity: Medium
- Status: Resolved (Simulated)
- Affected System: NovaMart ETL Pipeline
- Affected File: sales_orders.csv

## 2. Incident Description

Some sales records contain missing mandatory fields such as order_id, customer_id, product_id, or order_date.

These incomplete records cannot be safely processed and loaded into the sales table.

## 3. Business Impact

- Incomplete sales records.
- Incorrect sales reporting.
- Possible loss of valid business transactions.
- Reduced data reliability.

## 4. Root Cause

The source system generated sales records without validating mandatory fields before exporting the CSV file.

## 5. Troubleshooting Steps

1. Identify records containing NULL or empty values.
2. Check mandatory columns.
3. Separate incomplete records.
4. Store rejected records in rejected_records.
5. Continue processing valid records.

## 6. Resolution

Rejected records with missing mandatory fields and recorded their rejection reasons.

Valid records were allowed to continue through the ETL pipeline.

## 7. Preventive Actions

- Add mandatory field validation.
- Validate source files before processing.
- Maintain a rejection log.
- Monitor missing-value counts.

## 8. Expected Result

Incomplete records are rejected, while valid records are loaded successfully.

## 9. Learning Outcome

Data validation must happen before loading records into production database tables.
