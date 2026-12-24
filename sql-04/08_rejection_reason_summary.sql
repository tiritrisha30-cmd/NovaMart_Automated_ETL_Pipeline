
USE novamart_etl_db;

-- Summarize rejected records by reason

SELECT
    rejection_reason,
    COUNT(*) AS total_rejected_records
FROM rejected_records
GROUP BY rejection_reason
ORDER BY total_rejected_records DESC;
