
USE novamart_etl_db;

-- Calculate total orders and sales

SELECT
    COUNT(*) AS total_orders,
    SUM(gross_sales) AS total_gross_sales,
    SUM(discount) AS total_discount,
    SUM(net_sales) AS total_net_sales
FROM sales;
