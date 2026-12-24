USE novamart_etl;
SELECT run_id, batch_name, rows_read, rows_valid, rows_rejected, rows_inserted, rows_skipped_duplicate, (rows_valid - (rows_inserted + rows_skipped_duplicate)) AS diff FROM etl_run_log ORDER BY started_at DESC;
