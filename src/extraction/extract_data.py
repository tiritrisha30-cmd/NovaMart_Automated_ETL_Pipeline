from pathlib import Path
import pandas as pd


def _normalize_cols(df: pd.DataFrame) -> pd.DataFrame:
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
    return df


def extract_batch(raw_dir: str, batch_name: str) -> dict[str, pd.DataFrame]:
    batch_path = Path(raw_dir) / batch_name
    if not batch_path.exists():
        raise FileNotFoundError(f"Batch directory not found: {batch_path}")
    datasets = {}
    for name in ("sales_orders", "customers", "products", "stores"):
        csv_path = batch_path / f"{name}.csv"
        if not csv_path.exists() or csv_path.stat().st_size == 0:
            raise ValueError(f"Missing or empty source file: {csv_path}")
        df = pd.read_csv(csv_path, dtype=str)
        if df.empty:
            raise ValueError(f"Header-only or empty CSV: {csv_path}")
        datasets[name] = _normalize_cols(df)
    return datasets


def profile_datasets(datasets: dict[str, pd.DataFrame]) -> pd.DataFrame:
    rows = []
    for name, df in datasets.items():
        rows.append({
            "dataset": name,
            "row_count": len(df),
            "column_count": len(df.columns),
            "null_cells": int(df.isna().sum().sum()),
            "duplicate_rows": int(df.duplicated().sum()),
        })
    return pd.DataFrame(rows)