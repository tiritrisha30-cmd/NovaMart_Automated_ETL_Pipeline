
# Incident Report – INC_05: Database Unavailable

## 1. Incident Information

- Incident ID: INC_05
- Incident Name: Database Unavailable
- Category: Infrastructure Issue
- Severity: Critical
- Status: Resolved (Simulated)
- Affected System: NovaMart ETL Pipeline
- Affected Service: MySQL Database

## 2. Incident Description

The ETL pipeline cannot connect to the MySQL database.

The database may be stopped, unreachable, or refusing connections.

As a result, the pipeline cannot load processed records.

## 3. Business Impact

- ETL execution failure.
- Delayed sales reporting.
- Pending records remain unloaded.
- Business users may receive outdated reports.

## 4. Root Cause

Possible causes include:

- MySQL service stopped.
- Incorrect database credentials.
- Network connectivity failure.
- Incorrect host or port configuration.
- Database resource exhaustion.

## 5. Troubleshooting Steps

1. Check MySQL server availability.
2. Verify database connection settings.
3. Validate username and password.
4. Check network connectivity.
5. Review MySQL error logs.
6. Retry the connection after recovery.

## 6. Resolution

Restore MySQL availability and verify connectivity.

Retry the ETL load only after confirming database availability and checking whether any previous load partially succeeded.

## 7. Preventive Actions

- Monitor database availability.
- Configure connection timeouts.
- Implement controlled retry mechanisms.
- Maintain database backups.
- Avoid exposing database credentials in source code.

## 8. Expected Result

The pipeline should reconnect safely and process pending records without duplicating previously loaded data.

## 9. Learning Outcome

Database availability and recovery mechanisms are important for reliable ETL operations.
