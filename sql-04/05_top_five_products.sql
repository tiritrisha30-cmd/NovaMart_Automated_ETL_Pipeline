
USE novamart_etl_db;

-- Find the top five products by revenue

SELECT
    p.product_id,
    p.product_name,
    p.category,
    SUM(s.quantity) AS total_quantity_sold,
    SUM(s.net_sales) AS total_revenue
FROM sales s
INNER JOIN products p
    ON s.product_id = p.product_id
GROUP BY
    p.product_id,
    p.product_name,
    p.category
ORDER BY total_revenue DESC
LIMIT 5;
