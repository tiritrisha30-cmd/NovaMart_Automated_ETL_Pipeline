
USE novamart_etl_db;

CREATE TABLE IF NOT EXISTS rejected_records (
    rejection_id INT AUTO_INCREMENT PRIMARY KEY,
    run_id VARCHAR(50),
    source_file VARCHAR(255),
    record_id VARCHAR(50),
    rejection_reason VARCHAR(255),
    record_data JSON,
    rejected_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

DESCRIBE rejected_records;
