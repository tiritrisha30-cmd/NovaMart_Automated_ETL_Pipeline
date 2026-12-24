import pandas as pd


def transform_sales(valid_sales, customers_df, products_df, stores_df):
    df = valid_sales.drop_duplicates(subset=["order_id"]).copy()
    df["order_id"] = df["order_id"].str.strip()
    df["order_date"] = pd.to_datetime(df["order_date"]).dt.strftime("%Y-%m-%d")
    df["customer_id"] = df["customer_id"].str.strip()
    df["product_id"] = df["product_id"].str.strip()
    df["store_id"] = df["store_id"].str.strip()
    df["quantity"] = pd.to_numeric(df["quantity"], errors="raise").astype(int)
    df["unit_price"] = pd.to_numeric(df["unit_price"], errors="raise").round(2)
    df["discount"] = pd.to_numeric(df.get("discount", 0), errors="coerce").fillna(0.0).round(2)
    df["gross_sales"] = (df["quantity"] * df["unit_price"]).round(2)
    df["net_sales"] = (df["gross_sales"] - df["discount"]).clip(lower=0.0).round(2)
    enriched = (
        df.merge(customers_df.drop_duplicates("customer_id"), on="customer_id", how="left")
          .merge(products_df.drop_duplicates("product_id"), on="product_id", how="left", suffixes=("", "_prod"))
          .merge(stores_df.drop_duplicates("store_id"), on="store_id", how="left", suffixes=("", "_store"))
    )
    return df, enriched
