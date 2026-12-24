
# Post-Load Verification Report

## 1. Objective

Post-load verification checks whether data in the NovaMart target database is structurally valid, complete for the accepted records, and suitable for downstream SQL analysis.

## 2. Database

Database: novamart_etl_db

## 3. Target Tables

Core tables:

- customers
- products
- stores
- sales

Supporting tables:

- sales_staging
- rejected_records
- etl_run_log

## 4. Verification Checklist

| Check | Expected Result |
|---|---|
| Database and tables exist | Required objects are available |
| Sales primary key | No duplicate accepted order_id values |
| Required fields | Accepted sales have required values |
| Date values | Stored as valid date values |
| Numeric fields | Quantity, unit price, and discount use valid numeric values |
| Customer reference | Every accepted sale references an existing customer |
| Product reference | Every accepted sale references an existing product |
| Store reference | Every accepted sale references an existing store |
| Derived totals | Gross and net sales follow project formulas |
| Rejected records | Invalid records are separated from accepted sales |
| Incremental load | Previously loaded order IDs are not inserted again |

## 5. Batch Verification Results

### Batch 1

The confirmed Batch 1 reconciliation is:

- Staging: 113 rows
- Loaded into sales: 83 rows
- Rejected: 30 rows

The count check balances to 113.

### Batch 2

Batch 2 was processed.

Its source contains 114 sales rows and 40 distinct order IDs overlapping Batch 1.

The final target count attributable to Batch 2 is not available in the supplied source ZIP, so no unsupported loaded/rejected figure is stated.

## 6. Business Calculation Checks

```text
gross_sales = quantity × unit_price
net_sales   = gross_sales − discount
```

For valid records, verify that the stored derived values match these formulas.

## 7. Conclusion

The post-load checklist defines the database integrity and business-rule checks required after each load.

Batch 1's count reconciliation is confirmed. Batch 2 is recorded as processed, with its final database counts to be read from database execution evidence.

**Status: Both batches processed; verification criteria documented.**
