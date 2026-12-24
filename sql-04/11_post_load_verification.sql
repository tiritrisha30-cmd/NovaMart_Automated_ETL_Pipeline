
USE novamart_etl_db;

-- 1. Total loaded records
SELECT COUNT(*) AS total_loaded_records
FROM sales;

-- 2. Check duplicate order IDs
SELECT
    order_id,
    COUNT(*) AS duplicate_count
FROM sales
GROUP BY order_id
HAVING COUNT(*) > 1;

-- 3. Check missing required values
SELECT *
FROM sales
WHERE
    order_id IS NULL
    OR order_date IS NULL
    OR customer_id IS NULL
    OR product_id IS NULL
    OR store_id IS NULL;

-- 4. Verify gross and net sales calculations
SELECT *
FROM sales
WHERE
    gross_sales <> quantity * unit_price
    OR net_sales <> gross_sales - discount;

-- 5. Check invalid numeric values
SELECT *
FROM sales
WHERE
    quantity <= 0
    OR unit_price < 0
    OR discount < 0
    OR net_sales < 0;
