
# Incident Report – INC_06: Partial Load

## 1. Incident Information

- Incident ID: INC_06
- Incident Name: Partial Load
- Category: ETL Processing Issue
- Severity: High
- Status: Resolved (Simulated)
- Affected System: NovaMart ETL Pipeline
- Affected Tables: sales, sales_staging

## 2. Incident Description

The ETL pipeline processes a batch of records but fails before all valid records are loaded into the sales table.

For example:

- Source records: 100
- Valid records: 90
- Loaded records: 60
- Pending valid records: 30

The expected number of valid records was not completely loaded.

## 3. Business Impact

- Incomplete sales data.
- Incorrect sales reports.
- Missing transactions.
- Inconsistent reconciliation results.

## 4. Root Cause

Possible causes include:

- Database connection interruption.
- SQL execution failure.
- Transaction failure.
- Application crash.
- Constraint violation.

## 5. Troubleshooting Steps

1. Compare source and valid record counts.
2. Check the actual loaded record count.
3. Review database and ETL logs.
4. Identify records not loaded.
5. Check whether the previous load committed.
6. Reload only the missing valid records.

## 6. Resolution

Reconcile source, valid, rejected, and loaded records.

Resume loading from the pending records after confirming that previously loaded records will not be duplicated.

## 7. Preventive Actions

- Use database transactions.
- Implement batch-level reconciliation.
- Track ETL run IDs.
- Add retry and recovery logic.
- Use idempotent loading strategies.

## 8. Expected Result

All valid records are loaded exactly once, and rejected records are properly documented.

## 9. Learning Outcome

Record reconciliation helps detect incomplete ETL loads and ensures data completeness.
