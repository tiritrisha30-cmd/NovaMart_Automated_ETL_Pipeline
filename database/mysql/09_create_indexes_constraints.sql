
USE novamart_etl_db;

CREATE INDEX idx_sales_order_date
ON sales(order_date);

CREATE INDEX idx_sales_customer
ON sales(customer_id);

CREATE INDEX idx_sales_product
ON sales(product_id);

CREATE INDEX idx_sales_store
ON sales(store_id);

CREATE INDEX idx_run_status
ON etl_run_log(run_status);

CREATE INDEX idx_run_batch
ON etl_run_log(batch_name);

CREATE INDEX idx_rejection_run
ON rejected_records(run_id);

CREATE INDEX idx_rejection_reason
ON rejected_records(rejection_reason);

SHOW INDEX FROM sales;
SHOW INDEX FROM etl_run_log;
SHOW INDEX FROM rejected_records;
