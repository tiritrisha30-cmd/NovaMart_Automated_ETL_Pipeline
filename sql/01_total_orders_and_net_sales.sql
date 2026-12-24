USE novamart_etl;
SELECT COUNT(*) AS total_orders, SUM(gross_sales) AS gross_sales, SUM(net_sales) AS net_sales FROM fact_sales_orders;
