
# Incident Report – INC_02: Wrong Data Type

## 1. Incident Information

- Incident ID: INC_02
- Incident Name: Wrong Data Type
- Category: Data Quality Issue
- Severity: Medium
- Status: Resolved (Simulated)
- Affected System: NovaMart ETL Pipeline
- Affected File: sales_orders.csv

## 2. Incident Description

Some CSV records contain incorrect data types.

Examples:
- Quantity contains text instead of an integer.
- Unit price contains alphabetic characters.
- Discount contains invalid numeric values.

These values can cause conversion errors during ETL processing.

## 3. Business Impact

- Failed data transformations.
- Incorrect sales calculations.
- Rejected transactions.
- Inconsistent reporting.

## 4. Root Cause

The source file did not enforce consistent data types before exporting records.

## 5. Troubleshooting Steps

1. Inspect quantity, unit_price, and discount columns.
2. Identify non-numeric values.
3. Validate numeric conversions.
4. Reject invalid records.
5. Verify valid numeric values before loading.

## 6. Resolution

Invalid numeric records were separated and stored in rejected_records.

Valid numeric values were converted into their appropriate data types.

## 7. Preventive Actions

- Implement numeric validation.
- Define expected column data types.
- Add data type checks during ingestion.
- Maintain error logs.

## 8. Expected Result

Only records containing valid numeric values proceed to the transformation and loading stages.

## 9. Learning Outcome

Data type validation prevents incorrect calculations and database loading failures.
