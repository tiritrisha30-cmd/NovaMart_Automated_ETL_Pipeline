
# Incident Report – INC_08: Invalid Date Format

## 1. Incident Information

- Incident ID: INC_08
- Incident Name: Invalid Date
- Category: Data Quality Issue
- Severity: Medium
- Status: Resolved (Simulated)
- Affected System: NovaMart ETL Pipeline
- Affected File: sales_orders.csv

## 2. Incident Description

Some sales records contain invalid or inconsistent date formats.

Examples:

- 2026-12-24 (standard format)
- 24/12/2026 (alternative format)
- 2026/12/24 (alternative format)
- 2026-15-40 (invalid date)

Inconsistent date formats can cause conversion failures.

## 3. Business Impact

- Failed date conversions.
- Incorrect daily sales reports.
- Incorrect date filtering.
- Inconsistent time-based analysis.

## 4. Root Cause

Different source systems or users may generate dates using different formats.

Some records may also contain impossible calendar dates.

## 5. Troubleshooting Steps

1. Inspect the order_date column.
2. Identify different date formats.
3. Normalize supported date formats.
4. Validate calendar dates.
5. Reject invalid dates.
6. Store normalized dates in the final sales table.

## 6. Resolution

Supported date formats were converted into the standard YYYY-MM-DD format.

Invalid calendar dates were rejected and documented.

## 7. Preventive Actions

- Standardize date formats.
- Validate dates during ingestion.
- Use consistent database DATE columns.
- Add date conversion error handling.
- Monitor invalid date counts.

## 8. Expected Result

All loaded sales records contain valid dates in the standard YYYY-MM-DD format.

## 9. Learning Outcome

Date standardization is necessary for accurate time-based analysis and reporting.
