
# Testing Report

## 1. Objective

This report describes the test coverage prepared for the NovaMart ETL workflow.

It distinguishes supplied test inputs and documented checks from test executions for which no result evidence is available.

## 2. Test Areas

| Test Area | Purpose |
|---|---|
| Source-file structure | Confirm expected files and columns are present |
| Completeness | Detect missing required values |
| Data types | Detect non-numeric values in numeric columns |
| Date validation | Detect invalid or unsupported date values |
| Uniqueness | Detect duplicate order IDs |
| Referential integrity | Detect unknown customer, product, and store IDs |
| Transformation | Verify gross and net sales calculations |
| Incremental loading | Prevent reloading order IDs already processed |
| Reconciliation | Compare staging, accepted, rejected, and skipped counts |
| Post-load verification | Check target-table integrity |

## 3. Supplied Incident Test Inputs

The dataset ZIP includes controlled test files for:

- Missing discount column (INC_01)
- Wrong data type (INC_02)
- Invalid date (INC_08)
- Empty input, including zero-byte and header-only files (INC_09)

These files support negative testing of the corresponding validation paths.

## 4. Batch-Level Checks

### Batch 1

The recorded reconciliation result is:

```text
Staging rows: 113
Loaded rows:   83
Rejected rows: 30
```

The reconciliation check passes because:

83 + 30 = 113

### Batch 2

The source contains 114 sales rows and 40 distinct order IDs overlapping Batch 1.

The batch was processed with incremental-load handling.

The final Batch 2 SQL result counts are not present in the supplied ZIP and are not represented as a measured test result here.

## 5. Expected Test Outcomes

- Invalid required values should not enter the accepted sales table.
- Duplicate orders should not create duplicate target records.
- Unknown master references should be identified.
- Invalid dates and numeric values should be rejected or handled according to defined validation rules.
- A retry should not duplicate previously committed sales.
- Reconciliation should account for all source rows using mutually exclusive outcome categories.

## 6. Automation Evidence

This report does not claim that a Python automated test suite or a continuous-integration test run was executed.

The presence of test files and documented test cases is not the same as a successful automated test execution.

## 7. Conclusion

The project has defined validation and negative-test coverage for common ETL risks.

Batch 1's numerical reconciliation is confirmed, and Batch 2's processing is documented.

Execution claims beyond the available evidence should be supported by test output or database results.

**Status: Test scenarios and validation checks documented.**
