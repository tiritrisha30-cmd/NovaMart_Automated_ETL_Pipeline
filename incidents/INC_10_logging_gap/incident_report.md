
# Incident Report – INC_10: Logging Gap

## 1. Incident Information

- Incident ID: INC_10
- Incident Name: Logging Gap
- Category: Monitoring and Observability Issue
- Severity: Medium
- Status: Resolved (Simulated)
- Affected System: NovaMart ETL Pipeline
- Affected Table: etl_run_log

## 2. Incident Description

The ETL pipeline completes some processing steps without recording sufficient execution details in the etl_run_log table.

Important information such as run ID, start time, end time, record counts, or execution status may be missing.

## 3. Business Impact

- Difficult troubleshooting.
- Poor pipeline visibility.
- Incomplete execution history.
- Difficult batch reconciliation.
- Delayed incident investigation.

## 4. Root Cause

Possible causes include:

- Logging logic was not implemented.
- Pipeline failed before logging completion.
- Database logging operation failed.
- Execution status was not updated.
- Exception handling did not capture errors.

## 5. Troubleshooting Steps

1. Inspect the etl_run_log table.
2. Identify incomplete execution records.
3. Check missing run IDs and timestamps.
4. Review pipeline execution logs.
5. Verify success and failure logging.
6. Test logging during normal and failed runs.

## 6. Resolution

Update the ETL logging process to record each execution.

Capture:
- Run ID
- Batch name
- Start time
- End time
- Run status
- Source count
- Valid count
- Rejected count
- Loaded count
- Error message

## 7. Preventive Actions

- Implement centralized logging.
- Record every pipeline execution.
- Capture exceptions and error messages.
- Monitor incomplete log records.
- Use unique run IDs for each batch.
- Reconcile logged counts against actual database counts.

## 8. Expected Result

Every ETL execution should have a corresponding log entry with accurate execution details.

## 9. Learning Outcome

Logging and monitoring make ETL pipelines easier to troubleshoot, audit, and maintain.
