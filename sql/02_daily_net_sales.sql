USE novamart_etl;
SELECT order_date, COUNT(*) AS orders, SUM(net_sales) AS net_sales FROM fact_sales_orders GROUP BY order_date ORDER BY order_date;
