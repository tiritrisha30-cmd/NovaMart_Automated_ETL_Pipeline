
# Source Data Profiling Report

## 1. Project Information

| Item | Details |
|---|---|
| Project | NovaMart – Automated ETL Pipeline |
| Repository | NovaMart_Automated_ETL_Pipeline |
| Source Format | CSV |
| Source Batches | Batch 1 and Batch 2 |
| Processing Status | Both batches completed |

## 2. Source Files and Record Counts

The following counts were measured directly from the supplied dataset ZIP. They represent source-file rows before validation, deduplication, or database loading.

| Batch | Source File | Rows |
|---|---|---:|
| Batch 1 | sales_orders.csv | 113 |
| Batch 1 | customers.csv | 57 |
| Batch 1 | products.csv | 43 |
| Batch 1 | stores.csv | 32 |
| Batch 2 | sales_orders.csv | 114 |
| Batch 2 | customers.csv | 63 |
| Batch 2 | products.csv | 43 |
| Batch 2 | stores.csv | 35 |

## 3. Sales File Structure

The sales files contain the following columns:

- order_id
- order_date
- customer_id
- product_id
- quantity
- unit_price
- discount
- store_id

Customer, product, and store files provide the corresponding reference data.

## 4. Profiling Findings

### Batch 1

- 113 source sales rows were present.
- 3 additional duplicate occurrences were found when counting repeated order_id values (6 rows belong to repeated-ID groups).
- Blank values were present in several sales columns.
- Date values included multiple formats and invalid or blank values.
- Numeric fields included blank, non-numeric, and negative values.
- Reference checks identified missing or unknown customer, product, and store identifiers.

### Batch 2

- 114 source sales rows were present.
- 2 additional duplicate occurrences were found within Batch 2 (4 rows belong to repeated-ID groups).
- 40 distinct order IDs overlap with Batch 1.
- Date values included invalid entries.
- Quantity and discount fields included non-numeric or negative values.
- Reference checks identified unknown customer, product, and store identifiers.

## 5. Profiling Interpretation

The two batches are not clean, analysis-ready datasets. They require validation before loading into the final sales table.

Batch 2 also requires incremental-load handling because some order IDs already exist in Batch 1.

The master files should be checked for duplicate keys and referential consistency before they are used to validate sales records.

## 6. Conclusion

Source profiling was performed for all eight CSV files across both batches. The findings informed the validation, data-quality, deduplication, and incremental-loading rules used by the NovaMart ETL workflow.

**Status: Completed for Batch 1 and Batch 2.**
