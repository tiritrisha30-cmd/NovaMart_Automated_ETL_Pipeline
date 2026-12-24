from pathlib import Path
import pandas as pd
from src.extraction.extract_data import extract_batch, profile_datasets
from src.validation.validate_schema import validate_sales_schema, split_valid_and_rejected
from src.transformation.clean_data import transform_sales
from src.loading.load_to_mysql import get_connection, upsert_dimensions, load_sales_incremental, log_run_status
from src.monitoring.run_logger import generate_run_id, get_logger


def run_pipeline(config: dict, batch_name: str) -> str:
    run_id = generate_run_id(batch_name)
    logger = get_logger(run_id, config["paths"]["logs_dir"])
    paths = config["paths"]
    for p in ("staging_dir", "processed_dir", "rejected_dir", "audit_dir"):
        Path(paths[p]).mkdir(parents=True, exist_ok=True)
    metrics = {"rows_read": 0, "rows_valid": 0, "rows_rejected": 0, "rows_inserted": 0, "rows_skipped_duplicate": 0}
    conn = None
    try:
        logger.info("Starting ETL run %s for %s", run_id, batch_name)
        datasets = extract_batch(paths["raw_dir"], batch_name)
        profile_datasets(datasets).to_csv(Path(paths["audit_dir"]) / "source_profiling_summary.csv", index=False)
        sales_raw = datasets["sales_orders"]
        metrics["rows_read"] = len(sales_raw)
        missing_cols = validate_sales_schema(sales_raw, config["pipeline"]["required_sales_columns"])
        if missing_cols:
            raise ValueError(f"Schema check failed; missing columns: {missing_cols}")
        sales_raw.to_csv(Path(paths["staging_dir"]) / "sales_orders_staging.csv", index=False)
        valid_sales, rejected_sales = split_valid_and_rejected(sales_raw, datasets["customers"], datasets["products"], datasets["stores"])
        metrics["rows_valid"] = len(valid_sales)
        metrics["rows_rejected"] = len(rejected_sales)
        rejected_sales.to_csv(Path(paths["rejected_dir"]) / "rejected_records.csv", index=False)
        if not rejected_sales.empty:
            rejected_sales["rejection_reason"].value_counts().reset_index(name="count").to_csv(Path(paths["rejected_dir"]) / "rejection_summary.csv", index=False)
        cleaned_sales, final_dataset = transform_sales(valid_sales, datasets["customers"], datasets["products"], datasets["stores"])
        cleaned_sales.to_csv(Path(paths["processed_dir"]) / "sales_cleaned.csv", index=False)
        datasets["customers"].to_csv(Path(paths["processed_dir"]) / "customers_cleaned.csv", index=False)
        datasets["products"].to_csv(Path(paths["processed_dir"]) / "products_cleaned.csv", index=False)
        datasets["stores"].to_csv(Path(paths["processed_dir"]) / "stores_cleaned.csv", index=False)
        final_dataset.to_csv(Path(paths["processed_dir"]) / "final_sales_dataset.csv", index=False)
        conn = get_connection(config["mysql"])
        upsert_dimensions(conn, datasets["customers"], datasets["products"], datasets["stores"])
        inserted, skipped = load_sales_incremental(conn, cleaned_sales, batch_name, run_id)
        metrics["rows_inserted"] = inserted
        metrics["rows_skipped_duplicate"] = skipped
        pd.DataFrame([{"run_id": run_id, "batch_name": batch_name, "completeness_pct": round((metrics["rows_valid"]/max(metrics["rows_read"],1))*100,2), "duplicate_rate_pct": round((skipped/max(metrics["rows_read"],1))*100,2)}]).to_csv(Path(paths["audit_dir"]) / "data_quality_scorecard.csv", index=False)
        pd.DataFrame([{**metrics, "run_id": run_id, "batch_name": batch_name, "status": "SUCCESS"}]).to_csv(Path(paths["audit_dir"]) / "pipeline_run_summary.csv", index=False)
        log_run_status(conn, run_id, batch_name, "SUCCESS", metrics)
        logger.info("Run %s completed: %s", run_id, metrics)
        return run_id
    except Exception as exc:
        logger.exception("Run %s failed: %s", run_id, exc)
        if conn is not None:
            try:
                log_run_status(conn, run_id, batch_name, "FAILED", metrics, str(exc))
            except Exception:
                pass
        raise
    finally:
        if conn is not None and conn.is_connected():
            conn.close()