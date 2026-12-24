
USE novamart_etl_db;

CREATE TABLE IF NOT EXISTS sales_staging (
    staging_id INT AUTO_INCREMENT PRIMARY KEY,
    run_id VARCHAR(50),
    order_id VARCHAR(30),
    order_date VARCHAR(50),
    customer_id VARCHAR(20),
    product_id VARCHAR(20),
    quantity VARCHAR(30),
    unit_price VARCHAR(30),
    discount VARCHAR(30),
    store_id VARCHAR(20)
);

DESCRIBE sales_staging;
