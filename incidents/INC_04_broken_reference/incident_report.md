
# Incident Report – INC_04: Broken Reference

## 1. Incident Information

- Incident ID: INC_04
- Incident Name: Broken Reference
- Category: Referential Integrity Issue
- Severity: High
- Status: Resolved (Simulated)
- Affected System: NovaMart ETL Pipeline
- Affected Tables: sales, customers, products, stores

## 2. Incident Description

Some sales records reference customer_id, product_id, or store_id values that do not exist in their corresponding master tables.

Example:
A sales record contains customer_id C999, but customer C999 does not exist in the customers table.

## 3. Business Impact

- Incomplete transaction information.
- Incorrect customer reports.
- Missing product and store details.
- Referential integrity problems.

## 4. Root Cause

Master data was missing, outdated, or incorrectly referenced in the source sales file.

## 5. Troubleshooting Steps

1. Compare sales customer IDs with customers.
2. Compare sales product IDs with products.
3. Compare sales store IDs with stores.
4. Identify missing references.
5. Investigate the source data.
6. Reject or quarantine unresolved records.

## 6. Resolution

Records with unresolved references were rejected and recorded in rejected_records.

Valid records with matching master references were retained.

## 7. Preventive Actions

- Validate foreign key references.
- Maintain master data consistently.
- Run reference checks before loading.
- Monitor missing reference counts.
- Enforce database foreign key constraints where appropriate.

## 8. Expected Result

Every loaded sales record references an existing customer, product, and store.

## 9. Learning Outcome

Referential integrity ensures that connected database records remain consistent.
