
# Incident Report – INC_09: Empty Input File

## 1. Incident Information

- Incident ID: INC_09
- Incident Name: Empty Input
- Category: Data Ingestion Issue
- Severity: High
- Status: Resolved (Simulated)
- Affected System: NovaMart ETL Pipeline
- Affected File: sales_orders.csv

## 2. Incident Description

The ETL pipeline receives an empty sales CSV file or a file containing only column headers without any data records.

Processing an empty file may produce an unsuccessful or meaningless ETL run.

## 3. Business Impact

- No new sales records are processed.
- Sales reports may remain outdated.
- ETL execution may be wasted.
- Batch completion may be incorrectly reported.

## 4. Root Cause

Possible causes include:

- Source system generated an empty export.
- File transfer was incomplete.
- Incorrect file path.
- Export process failed.
- Data extraction returned zero records.

## 5. Troubleshooting Steps

1. Verify that the input file exists.
2. Check file size.
3. Verify the CSV header.
4. Count the actual data rows.
5. Check the source extraction process.
6. Contact the source system owner if necessary.

## 6. Resolution

Stop normal processing when the file contains no data records.

Record the empty-input condition in the pipeline logs and investigate the source.

Do not treat an empty file as a successful data load.

## 7. Preventive Actions

- Validate file existence.
- Check file size and record count.
- Validate required CSV headers.
- Implement empty-file detection.
- Alert operators when expected data is missing.

## 8. Expected Result

The pipeline detects empty input files and records a clear status instead of silently completing.

## 9. Learning Outcome

Input validation prevents unnecessary processing and misleading ETL success reports.
