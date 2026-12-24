
# Pipeline Run Summary

## 1. Project

NovaMart – Automated ETL Pipeline

## 2. Source Batch Summary

| Measure | Batch 1 | Batch 2 |
|---|---:|---:|
| Sales source rows | 113 | 114 |
| Customer source rows | 57 | 63 |
| Product source rows | 43 | 43 |
| Store source rows | 32 | 35 |
| Processing status | Completed | Completed |

## 3. Batch 1 Result

| Measure | Count |
|---|---:|
| Sales staging rows | 113 |
| Accepted sales rows | 83 |
| Rejected rows | 30 |
| Reconciliation difference | 0 |

## 4. Batch 2 Notes

- Batch 2 sales source contains 114 rows.
- 40 distinct order IDs also appear in Batch 1.
- Batch 2 was processed as an incremental batch.
- Final loaded, rejected, and duplicate-skipped database counts are not included in the supplied dataset evidence.

## 5. Pipeline Controls

The workflow includes:

- Source profiling
- Staging
- Validation
- Data cleaning
- Master-reference checks
- Duplicate handling
- Sales calculations
- Loading
- Post-load verification

## 6. Run Logging Note

The database includes an etl_run_log table, and the sales table includes a run_id column.

Actual run identifiers, timestamps, and status values should only be reported from recorded rows in etl_run_log.

Table creation alone is not evidence of completed run logging.

## 7. Overall Status

| Work Item | Status |
|---|---|
| Batch 1 source processing | Completed |
| Batch 1 reconciliation | Completed |
| Batch 2 source processing | Completed |
| Batch 2 incremental processing | Completed |
| Batch 2 numeric reconciliation evidence | Not present in supplied dataset |

**Overall batch-processing status: Completed for both batches.**
