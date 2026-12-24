
USE novamart_etl_db;

-- Compare source, loaded, and rejected records

SELECT
    (SELECT COUNT(*) FROM sales_staging)
        AS source_records,

    (SELECT COUNT(*) FROM sales)
        AS loaded_records,

    (SELECT COUNT(DISTINCT record_id)
     FROM rejected_records)
        AS rejected_records;
