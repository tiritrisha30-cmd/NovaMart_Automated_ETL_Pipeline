USE novamart_etl;
SELECT s.region, s.store_name, SUM(f.net_sales) AS net_sales FROM fact_sales_orders f JOIN stores s ON f.store_id = s.store_id GROUP BY s.region, s.store_name ORDER BY net_sales DESC;
