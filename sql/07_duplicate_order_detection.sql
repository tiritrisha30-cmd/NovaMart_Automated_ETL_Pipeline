USE novamart_etl;
SELECT order_id, COUNT(*) AS cnt FROM fact_sales_orders GROUP BY order_id HAVING cnt > 1;
