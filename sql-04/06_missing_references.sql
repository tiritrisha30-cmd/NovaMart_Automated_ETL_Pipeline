
USE novamart_etl_db;

-- Find sales records with missing master references

SELECT
    s.order_id,
    s.customer_id,
    s.product_id,
    s.store_id,
    CASE
        WHEN c.customer_id IS NULL THEN 'Missing Customer'
        WHEN p.product_id IS NULL THEN 'Missing Product'
        WHEN st.store_id IS NULL THEN 'Missing Store'
    END AS missing_reference
FROM sales s
LEFT JOIN customers c
    ON s.customer_id = c.customer_id
LEFT JOIN products p
    ON s.product_id = p.product_id
LEFT JOIN stores st
    ON s.store_id = st.store_id
WHERE
    c.customer_id IS NULL
    OR p.product_id IS NULL
    OR st.store_id IS NULL;
