
# Data Validation Report

## 1. Objective

This report documents the validation rules applied to NovaMart source data before records are accepted into the target database.

## 2. Validation Scope

Validation covered the sales, customer, product, and store CSV files in both source batches.

## 3. Sales Record Validation Rules

| Field / Check | Validation Rule | Expected Action When Invalid |
|---|---|---|
| order_id | Must be present and unique for an accepted order | Reject or exclude duplicate/missing order |
| order_date | Must be a valid date | Reject or correct only when a supported format is unambiguous |
| customer_id | Must match a customer master record | Reject invalid reference |
| product_id | Must match a product master record | Reject invalid reference |
| store_id | Must match a store master record | Reject invalid reference |
| quantity | Must be numeric and positive | Reject invalid quantity |
| unit_price | Must be numeric and non-negative | Reject invalid price |
| discount | Must be numeric and non-negative and follow the permitted transaction limit | Reject invalid discount |
| Duplicate order | An order already accepted must not be loaded again | Skip or reject according to duplicate policy |

## 4. Master Data Validation

- Customer records are checked using customer_id.
- Product records are checked using product_id.
- Store records are checked using store_id.
- Reference values are trimmed and compared consistently where supported by the implemented transformation.
- Unknown identifiers must not silently create invalid relationships in the sales table.

## 5. Batch-Specific Considerations

### Batch 1

Batch 1 contained missing values, duplicate order IDs, inconsistent date representations, invalid numeric values, and unknown references.

The recorded Batch 1 result was:

- Source/staging records: 113
- Accepted sales records: 83
- Rejected records: 30

### Batch 2

Batch 2 contained invalid dates, invalid quantity/discount values, unknown references, repeated order IDs within the batch, and 40 distinct order IDs that also occur in Batch 1.

The incremental process must prevent previously loaded orders from being inserted again.

The supplied source files establish these input conditions. They do not independently establish the final Batch 2 accepted/rejected totals.

## 6. Validation Outcome

Both batches were processed through the project workflow.

Batch 1's numerical reconciliation is recorded above. Batch 2 is documented as processed, while its final database-level counts should be taken from actual MySQL execution results rather than estimated from source profiling.

## 7. Conclusion

Validation rules address completeness, data type, date validity, numeric ranges, uniqueness, and referential integrity.

These checks help prevent invalid and duplicate sales data from entering the target table.

**Status: Validation process completed for both batches.**
