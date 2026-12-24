
USE novamart_etl_db;

-- Calculate daily sales performance

SELECT
    order_date,
    COUNT(*) AS total_orders,
    SUM(gross_sales) AS daily_gross_sales,
    SUM(discount) AS daily_discount,
    SUM(net_sales) AS daily_net_sales
FROM sales
GROUP BY order_date
ORDER BY order_date;
