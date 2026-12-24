
USE novamart_etl_db;

-- Calculate revenue by product category

SELECT
    p.category,
    COUNT(s.order_id) AS total_orders,
    SUM(s.quantity) AS total_quantity_sold,
    SUM(s.net_sales) AS category_net_sales
FROM sales s
INNER JOIN products p
    ON s.product_id = p.product_id
GROUP BY p.category
ORDER BY category_net_sales DESC;
