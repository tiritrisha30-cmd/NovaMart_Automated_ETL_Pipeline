
# Data Reconciliation Report

## 1. Objective

Reconciliation verifies that source records are accounted for during ETL processing and that accepted records are not silently lost or duplicated.

## 2. Batch 1 Reconciliation

The confirmed Batch 1 result is:

| Reconciliation Measure | Count |
|---|---:|
| Rows in sales_staging | 113 |
| Accepted rows loaded into sales | 83 |
| Rejected rows | 30 |
| Difference | 0 |

Check:

113 = 83 + 30

**Batch 1 Status: Reconciled.**

## 3. Batch 2 Reconciliation

| Measure | Value |
|---|---:|
| Source rows in batch_02/sales_orders.csv | 114 |
| Distinct order IDs also present in Batch 1 | 40 |
| Batch processing status | Completed |
| Final loaded count | Not available in supplied evidence |
| Final rejected count | Not available in supplied evidence |
| Duplicate-skipped count | Not available in supplied evidence |

The 40 overlapping IDs are a source-level comparison.

They should not automatically be described as 40 rejected rows. The actual outcome depends on the implemented duplicate-handling logic and the records that passed other validation rules.

## 4. Combined Source Volume

| Source File | Batch 1 | Batch 2 | Combined Source Rows |
|---|---:|---:|---:|
| sales_orders.csv | 113 | 114 | 227 |
| customers.csv | 57 | 63 | 120 |
| products.csv | 43 | 43 | 86 |
| stores.csv | 32 | 35 | 67 |

These are source-file row totals, not counts of unique entities or final database rows. Master records may overlap between batches.

## 5. Reconciliation Rules

For each batch, use the following accounting model:

```text
Source staging rows
= accepted rows
+ rejected rows
+ duplicate-skipped rows
+ other explicitly documented exclusions
```

Use mutually exclusive categories so a row is counted only once.

If duplicates are included in the rejected count, do not count them again as duplicate-skipped rows.

## 6. Conclusion

Batch 1 is numerically reconciled.

Batch 2 is documented as processed, and its source-level overlap with Batch 1 is identified.

Its final database reconciliation figures must be taken from actual MySQL results.

**Status: Batch 1 reconciled; Batch 2 processing completed.**
