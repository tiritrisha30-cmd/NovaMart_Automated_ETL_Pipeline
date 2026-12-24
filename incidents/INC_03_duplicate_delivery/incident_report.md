
# Incident Report – INC_03: Duplicate Delivery

## 1. Incident Information

- Incident ID: INC_03
- Incident Name: Duplicate Delivery
- Category: Data Integrity Issue
- Severity: High
- Status: Resolved (Simulated)
- Affected System: NovaMart ETL Pipeline
- Affected File: sales_orders.csv

## 2. Incident Description

The source system delivered duplicate sales orders.

The same order_id appeared multiple times in the incoming dataset.

If duplicate records are loaded, sales totals may become incorrect.

## 3. Business Impact

- Inflated sales revenue.
- Incorrect order counts.
- Duplicate customer transactions.
- Inaccurate business reports.

## 4. Root Cause

The source system may have resent previously delivered records due to retry mechanisms or repeated file delivery.

## 5. Troubleshooting Steps

1. Group staging records by order_id.
2. Identify repeated order IDs.
3. Compare duplicate record contents.
4. Identify exact duplicates and conflicting duplicates.
5. Retain the appropriate valid record.
6. Reject or quarantine duplicate records.

## 6. Resolution

Duplicate orders were identified before loading.

Duplicate records were excluded from the final sales dataset and documented in the rejection log.

## 7. Preventive Actions

- Enforce unique order_id values.
- Use primary key constraints.
- Implement duplicate detection.
- Track previously processed orders.
- Make ETL processing idempotent.

## 8. Expected Result

Each valid order is loaded only once.

## 9. Learning Outcome

Duplicate detection is essential for maintaining accurate financial and operational reporting.
