
# Incident Report – INC_07: Incorrect Sales Totals

## 1. Incident Information

- Incident ID: INC_07
- Incident Name: Incorrect Totals
- Category: Data Accuracy Issue
- Severity: High
- Status: Resolved (Simulated)
- Affected System: NovaMart ETL Pipeline
- Affected Columns: gross_sales, net_sales

## 2. Incident Description

The calculated sales totals do not match the expected business calculations.

Expected calculations:

Gross Sales = Quantity × Unit Price

Net Sales = Gross Sales − Discount

Incorrect calculations may result in misleading sales reports.

## 3. Business Impact

- Incorrect revenue reports.
- Inaccurate financial analysis.
- Wrong product performance results.
- Poor business decision-making.

## 4. Root Cause

Possible causes include:

- Incorrect discount calculations.
- Incorrect quantity values.
- Duplicate records.
- Wrong unit prices.
- Incorrect transformation logic.

## 5. Troubleshooting Steps

1. Compare quantity and unit_price.
2. Recalculate gross_sales.
3. Verify discount values.
4. Recalculate net_sales.
5. Compare SQL results with expected calculations.
6. Investigate discrepancies.

## 6. Resolution

Correct the transformation logic and reprocess affected records after verifying the source values.

Run post-load verification queries to confirm the calculations.

## 7. Preventive Actions

- Validate sales formulas.
- Add calculation tests.
- Reconcile financial totals.
- Monitor unusual sales values.
- Maintain transformation documentation.

## 8. Expected Result

All sales records should satisfy:

gross_sales = quantity × unit_price

net_sales = gross_sales − discount

## 9. Learning Outcome

Calculation validation ensures that analytical reports reflect accurate business values.
