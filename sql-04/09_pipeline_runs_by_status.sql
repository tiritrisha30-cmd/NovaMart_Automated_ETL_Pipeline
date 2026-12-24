
USE novamart_etl_db;

-- Summarize pipeline executions by status

SELECT
    run_status,
    COUNT(*) AS total_runs,
    SUM(source_count) AS total_source_records,
    SUM(valid_count) AS total_valid_records,
    SUM(rejected_count) AS total_rejected_records,
    SUM(loaded_count) AS total_loaded_records
FROM etl_run_log
GROUP BY run_status
ORDER BY total_runs DESC;
