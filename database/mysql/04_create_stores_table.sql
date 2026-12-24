
USE novamart_etl_db;

CREATE TABLE IF NOT EXISTS stores (
    store_id VARCHAR(20) PRIMARY KEY,
    store_name VARCHAR(150),
    city VARCHAR(100),
    region VARCHAR(100)
);

DESCRIBE stores;

