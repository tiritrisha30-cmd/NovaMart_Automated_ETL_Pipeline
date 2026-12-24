
# Final Project Report

# NovaMart – Automated ETL Pipeline

## 1. Executive Summary

The NovaMart Automated ETL Pipeline is a retail data-engineering project designed to process sales and master-data CSV files, validate source records, apply data-quality rules, load accepted records into a MySQL database, and support downstream analysis through SQL queries.

The project processes two source batches. Batch 1 and Batch 2 are both recorded as completed.

The workflow addresses common data problems such as missing values, invalid dates, invalid numeric values, duplicate orders, and broken master-data references.

## 2. Project Objectives

- Organize incoming retail data into manageable source batches.
- Design a relational MySQL database for retail sales data.
- Stage raw sales records before final loading.
- Validate and clean source data.
- Protect the target from duplicate orders.
- Check customer, product, and store references.
- Calculate gross and net sales.
- Separate invalid records from accepted sales.
- Reconcile source and target record counts.
- Prepare SQL analysis and operational documentation.

## 3. Technology and Data

| Component | Technology / Format |
|---|---|
| Source Data | CSV |
| Database | MySQL |
| Database Client | MySQL Workbench |
| Development Environment | Visual Studio Code |
| Query Language | SQL |
| Version Control | Git and GitHub |

## 4. Dataset Summary

The supplied dataset contains four CSV files for each of two batches.

| Source File | Batch 1 Rows | Batch 2 Rows | Combined Rows |
|---|---:|---:|---:|
| sales_orders.csv | 113 | 114 | 227 |
| customers.csv | 57 | 63 | 120 |
| products.csv | 43 | 43 | 86 |
| stores.csv | 32 | 35 | 67 |

These values are source-file row counts. They are not final database row counts or unique entity counts.

## 5. Database Design

Database name:

```text
novamart_etl_db
```

Core tables:

- customers
- products
- stores
- sales

Supporting tables:

- sales_staging
- rejected_records
- etl_run_log

The sales table contains a run_id column intended to support run association.

Actual run-level audit values should be taken from populated records, not inferred from the schema.

## 6. ETL Process

### Extract

Read the source CSV files from Batch 1 and Batch 2 and place incoming sales records into staging before validation.

### Transform

- Validate required columns and values.
- Standardize supported date and identifier formats.
- Validate numeric data and business rules.
- Check master-data references.
- Detect duplicate order IDs.
- Apply incremental-load checks for Batch 2.
- Calculate gross and net sales.

### Load

Load accepted sales into the target sales table and keep invalid records separate in the rejection workflow.

Master data is maintained in the corresponding customer, product, and store tables.

## 7. Business Calculations

```text
gross_sales = quantity × unit_price
net_sales   = gross_sales − discount
```

These calculations depend on valid numeric inputs.

## 8. Data Quality Findings

The source datasets contain examples of:

- Missing values.
- Duplicate order IDs.
- Invalid date values and multiple date representations.
- Invalid or negative numeric values.
- Unknown customer, product, and store references.
- Order IDs repeated across batches.

There are 40 distinct order IDs shared between Batch 1 and Batch 2.

This makes duplicate protection important during incremental loading.

## 9. Execution and Reconciliation Results

### Batch 1

| Measure | Count |
|---|---:|
| Sales staging rows | 113 |
| Accepted sales rows | 83 |
| Rejected rows | 30 |
| Reconciliation difference | 0 |

The Batch 1 reconciliation balances:

113 = 83 + 30

### Batch 2

Batch 2 contained 114 source sales rows and was processed using incremental-load handling.

Its 40 distinct order IDs overlapping Batch 1 were considered in duplicate protection.

The supplied source ZIP does not contain the final MySQL loaded/rejected/duplicate-skipped counts for Batch 2.

Those values are intentionally omitted rather than estimated.

## 10. SQL Analysis

The project SQL folder contains queries intended to support analysis and verification, including:

- Total orders and net sales.
- Daily net sales.
- Sales by store and region.
- Sales by product category.
- Top five products.
- Missing reference checks.
- Duplicate order detection.
- Rejection reason summaries.
- Pipeline run status summaries.
- Run-count reconciliation.
- Post-load verification.

A query file being present does not by itself prove that it was executed. Execution results should be retained as evidence where required.

## 11. Incident and Recovery Documentation

The project documents scenarios covering:

- Missing columns.
- Wrong data types.
- Duplicate delivery.
- Broken references.
- Database unavailability.
- Partial loads.
- Incorrect totals.
- Invalid dates.
- Empty inputs.
- Logging gaps.

These are documented test scenarios and should not be represented as actual production incidents unless supported by incident evidence.

## 12. Testing and Verification

The project defines checks for source structure, completeness, data types, dates, uniqueness, referential integrity, calculations, incremental loading, reconciliation, and post-load integrity.

Batch 1's count reconciliation is confirmed.

Batch 2 processing is recorded as completed.

No claim is made here that a separate automated Python test suite or CI pipeline passed.

## 13. Project Outcome

- Both source batches were processed.
- The MySQL database and staging/target structure were prepared.
- Data validation and quality rules were documented and applied in the workflow.
- Batch 1 was reconciled with 83 accepted and 30 rejected records.
- Batch 2 was processed with incremental-load considerations.
- SQL analysis and operational documentation were organized in the repository.

## 14. Conclusion

The NovaMart project demonstrates a structured retail ETL workflow using CSV source data and a MySQL target database.

It addresses data validation, cleaning, duplicate protection, referential integrity, calculated sales measures, and reconciliation.

Processing of both Batch 1 and Batch 2 is complete.

**Final batch-processing status: COMPLETED.**
