
# ETL Execution Report

## 1. Overview

The NovaMart ETL workflow processes retail CSV files and prepares validated sales data for relational storage and analysis.

## 2. ETL Workflow

### Extract

- Read sales_orders.csv, customers.csv, products.csv, and stores.csv from Batch 1.
- Read the corresponding files from Batch 2.
- Load sales input into the staging area before applying validation.

### Transform

- Inspect source structure and required columns.
- Standardize supported identifier and date representations.
- Validate required fields and numeric values.
- Check customer, product, and store references.
- Detect duplicates within the incoming batch.
- For Batch 2, check incoming order IDs against orders already loaded from Batch 1.
- Calculate gross and net sales for accepted records.

### Load

- Maintain customer, product, and store master data in their respective tables.
- Load accepted sales records into the sales table.
- Record rejected records in the rejection area according to the implemented database workflow.
- Avoid reloading orders already present in the target table.

## 3. Database Objects

Database: novamart_etl_db

The documented database objects are:

- customers
- products
- stores
- sales
- sales_staging
- etl_run_log
- rejected_records

The sales table includes a run_id column for associating records with a pipeline run.

The presence of the column alone does not prove that every row was populated with a run identifier.

## 4. Batch Execution Summary

| Batch | Source Sales Rows | Processing Status |
|---|---:|---|
| Batch 1 | 113 | Completed |
| Batch 2 | 114 | Completed |

Batch 1's recorded result was 83 accepted sales rows and 30 rejected rows.

Batch 2 was processed as an incremental batch because 40 distinct order IDs overlap with Batch 1.

## 5. Calculation Logic

```sql
gross_sales = quantity * unit_price
net_sales = gross_sales - discount
```

The calculation is applied only after the relevant numeric values pass validation.

## 6. Execution Controls

- Stage source data before final loading.
- Validate before inserting into the target table.
- Check duplicate order IDs to protect against duplicate loads.
- Check master-data references.
- Separate rejected records from accepted records.
- Perform post-load checks and reconciliation.

## 7. Limitations of Recorded Evidence

The supplied ZIP establishes source-file contents and source counts.

The confirmed Batch 1 SQL reconciliation is 113 staging, 83 loaded, and 30 rejected.

The final Batch 2 database counts and individual ETL run-log values are not available in the supplied dataset and are intentionally not invented here.

## 8. Conclusion

Both batches have been processed through the NovaMart workflow.

The process covers extraction, validation, transformation, incremental-load handling, and loading into the relational database.

**Status: Batch 1 and Batch 2 execution completed.**
