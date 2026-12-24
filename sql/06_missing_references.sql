USE novamart_etl;
SELECT f.order_id FROM fact_sales_orders f LEFT JOIN customers c ON f.customer_id = c.customer_id WHERE c.customer_id IS NULL;
