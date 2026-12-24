USE novamart_etl;
SELECT rejection_reason, COUNT(*) AS cnt FROM rejected_records GROUP BY rejection_reason ORDER BY cnt DESC;
