
USE novamart_etl_db;

CREATE TABLE IF NOT EXISTS etl_run_log (
    run_id VARCHAR(50) PRIMARY KEY,
    batch_name VARCHAR(100),
    start_time DATETIME,
    end_time DATETIME,
    run_status VARCHAR(30),
    source_count INT,
    valid_count INT,
    rejected_count INT,
    loaded_count INT,
    error_message TEXT
);

DESCRIBE etl_run_log;
