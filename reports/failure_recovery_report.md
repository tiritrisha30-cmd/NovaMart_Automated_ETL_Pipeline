
# Failure Recovery Report

## 1. Objective

This report defines the recovery approach for the failure scenarios considered in the NovaMart ETL project.

## 2. Recovery Principles

- Do not silently discard invalid records.
- Do not continue a load when required source structure is missing.
- Prevent duplicate orders during retries.
- Keep accepted and rejected outcomes distinguishable.
- Verify target data after recovery.
- Reconcile row counts before marking a run successful.

## 3. Recovery Procedures

| Scenario | Recovery Procedure |
|---|---|
| Missing required column | Stop the affected file load, report the missing column, correct the source/schema mapping, and rerun validation |
| Wrong data type | Isolate invalid rows, correct source values where authorized, and reprocess valid rows |
| Duplicate delivery | Check the target by business key and load only records not already accepted |
| Broken reference | Confirm the identifier against master data; correct the reference or reject the row |
| Database unavailable | Stop database writes, preserve input files, restore connectivity, and rerun safely |
| Partial load | Identify committed rows, use transaction/run information where available, and resume without duplication |
| Incorrect totals | Recalculate gross/net sales, compare with source values, and correct affected records through a controlled reload |
| Invalid date | Correct only when the intended date is unambiguous; otherwise reject for source correction |
| Empty input | Mark the file as empty/no-data and avoid treating it as a successful data load |
| Logging gap | Reconstruct counts from staging, target, and rejection records where possible; restore logging for future runs |

## 4. Safe Retry Strategy

1. Preserve the original source file.
2. Identify the affected batch and file.
3. Determine whether any records were already committed.
4. Use the business key (order_id) to identify previously loaded sales.
5. Reprocess only records that are eligible and not already loaded.
6. Rerun validation and post-load checks.
7. Record the final result and any remaining exceptions.

## 5. Batch 2 Incremental Recovery Consideration

Batch 2 shares 40 distinct order IDs with Batch 1.

A retry must check the target table before inserting a sales order.

The overlap count is not, by itself, the final number of rows to skip because other validation conditions may also apply.

## 6. Recovery Verification

After recovery, verify:

- The expected batch was processed.
- No order ID was loaded more than once.
- Accepted records have valid master references.
- Rejected records have a reason recorded where supported.
- Gross and net sales calculations are correct.
- Source-to-target reconciliation balances.

## 7. Conclusion

The recovery procedures are designed to make reruns controlled and safe.

The incident scenarios are documented test cases. This report does not claim that every recovery procedure was exercised against a live operational failure.

**Status: Recovery procedures documented for the project scenarios.**
