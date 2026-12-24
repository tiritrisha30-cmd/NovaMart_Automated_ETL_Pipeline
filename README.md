
# NovaMart – Automated ETL Pipeline

**A Retail Data Engineering Project | CSV Data Processing | MySQL | SQL**

![Project](https://img.shields.io/badge/Project-NovaMart-blue)
![Domain](https://img.shields.io/badge/Domain-Data%20Engineering-orange)
![Database](https://img.shields.io/badge/Database-MySQL-blue)
![Data Format](https://img.shields.io/badge/Data-CSV-green)
![Status](https://img.shields.io/badge/Batch%201%20%26%202-Completed-success)

---

## 1. Project Overview

The **NovaMart Automated ETL Pipeline** is a retail data engineering project designed to extract, validate, clean, transform, and load retail sales data from multiple CSV source files into a structured MySQL database.

The project simulates a real-world retail data integration scenario in which data arrives in separate batches and may contain missing values, duplicate records, invalid dates, incorrect numeric values, and inconsistent references.
## Pipeline Architecture – Day 4: NovaMart ETL

```text
          SOURCE CSVs + CONFIG
  sales_orders.csv | customers.csv
  products.csv     | stores.csv
             config.json
                  |
                  v
             PYTHON ETL
  --------------------------------
  Extract   : Read and profile CSVs
  Validate  : Check rules and IDs
  Transform : Clean, join, calculate
  Load      : Staging and upsert
  Log       : Run ID, status, counts
  --------------------------------
                  |
                  v
           STAGING / CLEAN
  Clean CSVs + rejected records
         with rejection reasons
                  |
                  v
        MYSQL: NovaMart_ETL_DB
  customers | products | stores
  sales | sales_staging
  etl_run_log | rejected_records
                  |
                  v
           VALIDATION CHECKS
  Row counts | Duplicates | Totals
          Safe rerun on failure
                  |
                  v
               REPORTING
  SQL queries | Quality scorecard
  Run summary | Final sales dataset
```

### Team Responsibilities
- **Poojita:** Extraction and profiling
- **Trisha:** Validation and transformation
- **Kavya:** MySQL and incremental loading
- **Twinkle:** Monitoring, reconciliation and recovery


The pipeline uses a staging-based processing approach to validate incoming records before loading accepted data into the target database.

It also supports incremental processing to prevent previously loaded orders from being inserted again.

## 2. Business Scenario

NovaMart is a retail company that receives sales information from multiple business sources.

The incoming data includes:

- Sales orders
- Customer information
- Product information
- Store information

As the business receives data in multiple batches, it needs a reliable process to:

- Combine data from different source files.
- Identify incomplete and invalid records.
- Prevent duplicate sales records.
- Maintain relationships between sales and master data.
- Calculate accurate sales values.
- Store validated data in a relational database.
- Generate reports for business analysis.

This project demonstrates how an ETL workflow can address these requirements.

## 3. Project Objectives

1. Process multiple batches of retail CSV data.
2. Design and implement a relational MySQL database.
3. Create staging tables for incoming source records.
4. Perform source profiling and data validation.
5. Clean and standardize inconsistent data.
6. Detect duplicate sales orders.
7. Validate customer, product, and store references.
8. Calculate gross sales and net sales.
9. Separate rejected records from accepted records.
10. Implement incremental-load considerations for Batch 2.
11. Perform data reconciliation and post-load verification.
12. Prepare SQL queries for business analysis.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| MySQL | Relational database management |
| MySQL Workbench | Database development and SQL execution |
| SQL | Data validation, transformation, reconciliation, and analysis |
| CSV | Source data format |
| Visual Studio Code | Project development and documentation |
| Git | Version control |
| GitHub | Repository hosting and project management |

## 5. Dataset Information

The project contains two source batches.

Each batch includes four CSV files.

### Batch 1

| File | Source Records |
|---|---:|
| sales_orders.csv | 113 |
| customers.csv | 57 |
| products.csv | 43 |
| stores.csv | 32 |

### Batch 2

| File | Source Records |
|---|---:|
| sales_orders.csv | 114 |
| customers.csv | 63 |
| products.csv | 43 |
| stores.csv | 35 |

### Combined Source Volume

| File | Combined Source Rows |
|---|---:|
| sales_orders.csv | 227 |
| customers.csv | 120 |
| products.csv | 86 |
| stores.csv | 67 |

**Note:** These are source-file row counts. They do not represent unique database records or final loaded row counts.

### Source Data Issues

The supplied datasets contain examples of:

- Missing values
- Duplicate order IDs
- Invalid date values
- Inconsistent date representations
- Invalid numeric values
- Negative numeric values
- Unknown customer references
- Unknown product references
- Unknown store references
- Duplicate order IDs across batches

There are 40 distinct order IDs shared between Batch 1 and Batch 2.

These conditions make validation and duplicate protection important parts of the ETL workflow.

## 6. Project Folder Structure

```text
NovaMart_Automated_ETL_Pipeline/
│
├── data/
│   ├── raw/
│   │   ├── batch_01/
│   │   │   ├── sales_orders.csv
│   │   │   ├── customers.csv
│   │   │   ├── products.csv
│   │   │   └── stores.csv
│   │   │
│   │   └── batch_02/
│   │       ├── sales_orders.csv
│   │       ├── customers.csv
│   │       ├── products.csv
│   │       └── stores.csv
│   │
│   └── incident_test_files/
│       ├── INC_01_missing_discount_column/
│       ├── INC_02_wrong_data_type/
│       ├── INC_08_invalid_date/
│       └── INC_09_empty_input/
│
├── database/
│   ├── schema/
│   │   ├── database_schema.sql
│   │   └── database_schema.png
│   │
│   └── mysql/
│       ├── 01_create_database.sql
│       ├── 02_create_customers_table.sql
│       ├── 03_create_products_table.sql
│       ├── 04_create_stores_table.sql
│       ├── 05_create_sales_table.sql
│       ├── 06_create_etl_run_log_table.sql
│       ├── 07_create_rejected_records_table.sql
│       ├── 08_create_staging_table.sql
│       └── 09_create_indexes_constraints.sql
│
├── sql/
│   ├── 01_total_orders_and_net_sales.sql
│   ├── 02_daily_net_sales.sql
│   ├── 03_store_region_sales.sql
│   ├── 04_category_sales.sql
│   ├── 05_top_five_products.sql
│   ├── 06_missing_references.sql
│   ├── 07_duplicate_order_detection.sql
│   ├── 08_rejection_reason_summary.sql
│   ├── 09_pipeline_runs_by_status.sql
│   ├── 10_run_count_reconciliation.sql
│   └── 11_post_load_verification.sql
│
├── incidents/
│   ├── INC_01_missing_field/
│   │   └── incident_report.md
│   ├── INC_02_wrong_data_type/
│   │   └── incident_report.md
│   ├── INC_03_duplicate_delivery/
│   │   └── incident_report.md
│   ├── INC_04_broken_reference/
│   │   └── incident_report.md
│   ├── INC_05_database_unavailable/
│   │   └── incident_report.md
│   ├── INC_06_partial_load/
│   │   └── incident_report.md
│   ├── INC_07_incorrect_totals/
│   │   └── incident_report.md
│   ├── INC_08_invalid_date/
│   │   └── incident_report.md
│   ├── INC_09_empty_input/
│   │   └── incident_report.md
│   └── INC_10_logging_gap/
│       └── incident_report.md
│
├── reports/
│   ├── source_profiling_report.md
│   ├── data_validation_report.md
│   ├── data_quality_report.md
│   ├── etl_execution_report.md
│   ├── reconciliation_report.md
│   ├── incident_analysis_report.md
│   ├── failure_recovery_report.md
│   ├── post_load_verification_report.md
│   ├── pipeline_run_summary.md
│   ├── testing_report.md
│   ├── individual_contributions.md
│   └── final_project_report.md
│
└── README.md
```

## 7. Database Design

**Database Name:** `novamart_etl_db`

The project uses a relational database structure to store retail information.

### Core Tables

| Table | Description |
|---|---|
| customers | Stores customer information |
| products | Stores product information |
| stores | Stores store information |
| sales | Stores validated sales transactions |

### Supporting Tables

| Table | Description |
|---|---|
| sales_staging | Holds incoming sales records before validation |
| rejected_records | Stores records rejected during data processing |
| etl_run_log | Supports pipeline execution tracking |

### Database Relationships

- One customer can have multiple sales orders.
- One product can appear in multiple sales orders.
- One store can be associated with multiple sales orders.
- Sales records reference customer, product, and store master records.

Refer to `database/schema/database_schema.png` for the database relationship diagram.

## 8. ETL Pipeline Architecture

The project follows the Extract, Transform, Load (ETL) approach.

```text
             SOURCE DATA
                  |
        +---------+---------+
        |                   |
     BATCH 1             BATCH 2
        |                   |
        +---------+---------+
                  |
                  v
          DATA EXTRACTION
                  |
                  v
           STAGING TABLE
                  |
                  v
          DATA VALIDATION
                  |
        +---------+---------+
        |                   |
        v                   v
   VALID RECORDS       INVALID RECORDS
        |                   |
        v                   v
 DATA TRANSFORMATION   REJECTED RECORDS
        |
        v
  DUPLICATE CHECK
        |
        v
  REFERENCE VALIDATION
        |
        v
  SALES CALCULATIONS
        |
        v
    MYSQL DATABASE
        |
        v
 POST-LOAD VERIFICATION
        |
        v
    SQL ANALYSIS
```

## 9. Data Transformation Rules

The project applies the following business calculations:

### Gross Sales

```text
gross_sales = quantity * unit_price
```

### Net Sales

```text
net_sales = gross_sales - discount
```

These calculations are applied to records with valid numeric inputs.

### Data Cleaning Rules

- Trim unnecessary whitespace from applicable identifiers.
- Normalize supported date formats.
- Convert numeric fields into their expected data types.
- Validate required columns and values.
- Check for duplicate order IDs.
- Validate foreign-key references.
- Reject invalid records rather than silently loading them.

## 10. Batch Processing

### Batch 1

Batch 1 was processed and reconciled.

| Measure | Records |
|---|---:|
| Staging records | 113 |
| Accepted records | 83 |
| Rejected records | 30 |
| Reconciliation difference | 0 |

Reconciliation:

```text
113 = 83 + 30
```

### Batch 2

Batch 2 was processed using incremental-load considerations.

- Source sales records: 114
- Distinct order IDs shared with Batch 1: 40
- Previously loaded orders must not be inserted again.

The final Batch 2 loaded, rejected, and duplicate-skipped counts should be taken from the actual MySQL execution results.

**Both batches are recorded as processed.**

## 11. Data Validation and Quality Checks

The following checks form part of the project validation approach:

| Validation | Purpose |
|---|---|
| Completeness | Identify missing required values |
| Data type validation | Identify invalid numeric values |
| Date validation | Identify invalid dates |
| Duplicate detection | Prevent duplicate sales orders |
| Referential integrity | Identify unknown master references |
| Numeric range validation | Identify negative or invalid values |
| Calculation validation | Verify gross and net sales |
| Reconciliation | Account for processed source records |

## 12. SQL Analysis

The `sql/` directory contains queries prepared for business analysis and data verification.

| SQL File | Purpose |
|---|---|
| 01_total_orders_and_net_sales.sql | Calculate total orders and net sales |
| 02_daily_net_sales.sql | Analyze daily net sales |
| 03_store_region_sales.sql | Analyze sales by store and region |
| 04_category_sales.sql | Analyze sales by product category |
| 05_top_five_products.sql | Identify top five products |
| 06_missing_references.sql | Identify missing master-data references |
| 07_duplicate_order_detection.sql | Detect duplicate orders |
| 08_rejection_reason_summary.sql | Summarize rejected records |
| 09_pipeline_runs_by_status.sql | Summarize pipeline run statuses |
| 10_run_count_reconciliation.sql | Support record-count reconciliation |
| 11_post_load_verification.sql | Verify loaded data |

## 13. Incident Management

The project documents ten incident scenarios:

| Incident ID | Scenario |
|---|---|
| INC_01 | Missing required field |
| INC_02 | Wrong data type |
| INC_03 | Duplicate delivery |
| INC_04 | Broken reference |
| INC_05 | Database unavailable |
| INC_06 | Partial load |
| INC_07 | Incorrect totals |
| INC_08 | Invalid date |
| INC_09 | Empty input |
| INC_10 | Logging gap |

These scenarios help document possible pipeline failures, their potential impact, and recovery procedures.

They are documented test scenarios, not claims of actual production incidents.

## 14. Reports and Documentation

The `reports/` directory contains the following documentation:

| Report | Description |
|---|---|
| source_profiling_report.md | Source dataset profiling |
| data_validation_report.md | Data validation rules |
| data_quality_report.md | Data quality findings |
| etl_execution_report.md | ETL execution documentation |
| reconciliation_report.md | Source-to-target reconciliation |
| incident_analysis_report.md | Incident scenario analysis |
| failure_recovery_report.md | Recovery procedures |
| post_load_verification_report.md | Post-load checks |
| pipeline_run_summary.md | Pipeline processing summary |
| testing_report.md | Testing coverage and results |
| individual_contributions.md | Project contribution summary |
| final_project_report.md | Complete project report |

## 15. How to Run the SQL Scripts

### Step 1: Create the Database

Open MySQL Workbench and execute:

```sql
CREATE DATABASE novamart_etl_db;
USE novamart_etl_db;
```

### Step 2: Create Database Tables

Execute the SQL files in the `database/mysql/` directory in the required order.

### Step 3: Import Source Data

Import the CSV source files from:

```text
data/raw/batch_01/
data/raw/batch_02/
```

Use the staging and master tables according to the project loading workflow.

### Step 4: Perform Validation

Apply the data validation and cleaning rules before loading accepted sales records.

### Step 5: Execute Analysis Queries

Run the SQL scripts inside the `sql/` directory to perform business analysis and verification.

### Step 6: Verify Results

Check:

- Record counts.
- Duplicate orders.
- Missing references.
- Rejected records.
- Sales calculations.
- Post-load data integrity.

## 16. Project Results

The project demonstrates:

- Processing of two retail source batches.
- Relational database design using MySQL.
- Staging-based data processing.
- Data validation and cleaning.
- Duplicate detection and incremental-load considerations.
- Referential integrity checks.
- Sales calculation logic.
- Rejected-record handling.
- SQL-based business analysis.
- Reconciliation and operational documentation.

### Confirmed Batch 1 Result

83 accepted records and 30 rejected records from 113 staging rows.

### Batch 2 Result

Batch 2 processing completed. Its exact final database counts are maintained as database-level results rather than estimated from the source dataset.

## 17. Future Enhancements

Potential extensions to the project include:

- Python-based ETL automation.
- Automated data-quality testing.
- Centralized pipeline monitoring.
- Power BI dashboard integration.
- Cloud-based data storage.
- Scheduled ETL execution.
- Automated notifications for failed runs.

These are possible extensions and are not represented as completed project features.

## 18. Conclusion

The NovaMart Automated ETL Pipeline demonstrates a structured approach to processing retail data using CSV files, MySQL, and SQL.

The project covers source profiling, data validation, data cleaning, staging, incremental-load considerations, database loading, reconciliation, and post-load verification.

By separating accepted and rejected records and applying duplicate and reference checks, the workflow supports more reliable retail data processing and analysis.

**Batch 1 and Batch 2 processing status: COMPLETED.**

---

## Author

**Project:** NovaMart – Automated ETL Pipeline  
**Repository:** NovaMart_Automated_ETL_Pipeline

