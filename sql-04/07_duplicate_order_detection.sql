
USE novamart_etl_db;

-- Detect duplicate order IDs in staging

SELECT
    order_id,
    COUNT(*) AS duplicate_count
FROM sales_staging
WHERE order_id IS NOT NULL
  AND TRIM(order_id) <> ''
GROUP BY order_id
HAVING COUNT(*) > 1
ORDER BY duplicate_count DESC;
