USE novamart_etl;
SELECT p.product_id, p.product_name, SUM(f.quantity) AS units_sold, SUM(f.net_sales) AS net_sales FROM fact_sales_orders f JOIN products p ON f.product_id = p.product_id GROUP BY p.product_id, p.product_name ORDER BY net_sales DESC LIMIT 5;
