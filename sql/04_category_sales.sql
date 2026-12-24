USE novamart_etl;
SELECT p.category, SUM(f.net_sales) AS net_sales FROM fact_sales_orders f JOIN products p ON f.product_id = p.product_id GROUP BY p.category ORDER BY net_sales DESC;
