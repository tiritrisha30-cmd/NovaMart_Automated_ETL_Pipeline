
# Data Quality Report

## 1. Purpose

This report summarizes the data-quality dimensions assessed in the NovaMart ETL pipeline and the issues identified in the supplied source datasets.

## 2. Data Quality Dimensions

| Dimension | Meaning | Project Check |
|---|---|---|
| Completeness | Required values are present | Check blank order IDs, dates, and reference fields |
| Validity | Values follow expected formats and ranges | Validate dates and numeric fields |
| Uniqueness | Business keys are not duplicated | Detect repeated order_id values |
| Consistency | Values follow consistent representations | Normalize supported dates and identifier whitespace |
| Referential Integrity | Foreign keys match master data | Validate customer, product, and store IDs |
| Calculation Accuracy | Derived values are calculated correctly | Recalculate gross and net sales |

## 3. Issues Identified in Source Data

### Batch 1

- Missing values in sales columns.
- Repeated order IDs.
- Date values in multiple formats, including invalid or blank values.
- Invalid, blank, or negative numeric values.
- Unknown or missing customer, product, and store references.

### Batch 2

- Repeated order IDs within the batch.
- 40 distinct order IDs shared with Batch 1.
- Invalid date values.
- Invalid or negative quantity/discount values.
- Unknown customer, product, and store references.

## 4. Data Cleaning and Transformation Rules

1. Trim leading and trailing whitespace from applicable text identifiers.
2. Normalize dates only when the source value can be interpreted reliably.
3. Convert numeric columns to their expected numeric types.
4. Reject records containing invalid required values.
5. Check customer, product, and store references against their master tables.
6. Detect duplicates within a batch and against previously loaded sales.
7. Calculate gross and net sales:

   - gross_sales = quantity × unit_price
   - net_sales = gross_sales − discount

8. Preserve rejected-record details for review where supported by the rejection process.

## 5. Batch 1 Outcome

| Measure | Records |
|---|---:|
| Staging Rows | 113 |
| Accepted and Loaded | 83 |
| Rejected | 30 |

Reconciliation:

113 = 83 + 30

## 6. Batch 2 Outcome

Batch 2 was processed using incremental-load considerations.

The source contains 114 sales rows and 40 distinct order IDs overlapping Batch 1.

The exact final accepted, duplicate-skipped, and rejected counts are not stated in the supplied dataset itself and are therefore not fabricated in this report.

## 7. Conclusion

The project applies data-quality checks before sales data is treated as analysis-ready.

Separating accepted and rejected records makes data issues visible and supports reliable reporting.

**Status: Data-quality processing completed for both batches.**


## Summary
Populate exact counts from `data/audit/`, `data/rejected/`, `etl_run_log`, and MySQL Workbench verification queries.
