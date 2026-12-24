
USE novamart_etl_db;

CREATE TABLE IF NOT EXISTS products (
    product_id VARCHAR(20) PRIMARY KEY,
    product_name VARCHAR(150),
    category VARCHAR(100),
    standard_price DECIMAL(12,2),
    active_flag VARCHAR(10)
);

DESCRIBE products;
