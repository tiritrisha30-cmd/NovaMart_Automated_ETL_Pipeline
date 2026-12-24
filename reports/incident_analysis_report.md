
# Incident Analysis Report

## 1. Purpose

This report documents the test scenarios prepared to evaluate how the NovaMart ETL workflow responds to common data and operational failures.

**Important:** The incident folders contain controlled test inputs. These scenarios are not evidence that the same incidents occurred in a live production environment.

## 2. Incident Scenarios

| Incident ID | Scenario | Test Purpose |
|---|---|---|
| INC_01 | Missing discount column | Verify required-column/schema validation |
| INC_02 | Wrong data type | Verify numeric type validation |
| INC_03 | Duplicate delivery | Verify duplicate-order protection |
| INC_04 | Broken reference | Verify foreign-key/reference checks |
| INC_05 | Database unavailable | Document expected response to database connection failure |
| INC_06 | Partial load | Verify safe handling of incomplete processing |
| INC_07 | Incorrect totals | Verify sales calculation and reconciliation |
| INC_08 | Invalid date | Verify date parsing and rejection |
| INC_09 | Empty input | Verify zero-byte and header-only file handling |
| INC_10 | Logging gap | Verify execution traceability |

## 3. Test Data Location

The supplied dataset ZIP includes test input folders for:

- INC_01_missing_discount_column
- INC_02_wrong_data_type
- INC_08_invalid_date
- INC_09_empty_input

The remaining incident folders in the project structure document additional scenarios and expected handling.

## 4. Risk and Impact Analysis

| Risk | Potential Impact | Recommended Control |
|---|---|---|
| Missing required column | Pipeline may fail or misread data | Validate schema before loading |
| Wrong numeric type | Incorrect calculations or load failure | Type conversion with error handling |
| Duplicate delivery | Duplicate sales and inflated totals | Idempotent load and unique order key |
| Broken reference | Orphan sales records | Master-data lookup and referential checks |
| Database unavailable | Interrupted load | Fail safely and retry after service recovery |
| Partial load | Inconsistent target data | Transaction control and run-level reconciliation |
| Incorrect totals | Misleading business reporting | Recalculate and reconcile derived amounts |
| Invalid date | Incorrect time-based analysis | Strict date validation |
| Empty input | Unnecessary or misleading successful run | Explicit empty-file detection |
| Logging gap | Difficult troubleshooting and audit | Record run status, counts, and error details |

## 5. Root-Cause Categories

The scenarios represent four broad categories:

1. Source-data problems: missing fields, invalid dates, invalid types, and empty files.
2. Integrity problems: duplicate orders and broken references.
3. Processing problems: partial loads and incorrect calculations.
4. Operational/observability problems: database unavailability and missing execution logs.

## 6. Conclusion

The incident scenarios provide a structured way to assess pipeline resilience.

They should be described as test scenarios unless an actual execution log or incident record confirms that a failure occurred.

**Status: Incident scenarios documented.**
