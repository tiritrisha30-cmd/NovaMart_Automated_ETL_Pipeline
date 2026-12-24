USE novamart_etl;
SELECT status, COUNT(*) AS run_count FROM etl_run_log GROUP BY status;
