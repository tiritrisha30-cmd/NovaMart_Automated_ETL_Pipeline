import pandas as pd


def validate_sales_schema(df: pd.DataFrame, required_cols: list[str]) -> list[str]:
    normalized = {c.strip().lower().replace(" ", "_") for c in required_cols}
    return sorted(normalized - set(df.columns))


def split_valid_and_rejected(sales_df, customers_df, products_df, stores_df):
    reasons = pd.Series("", index=sales_df.index, dtype="string")

    def add_reason(mask, msg):
        nonlocal reasons
        reasons = reasons.where(
            ~mask,
            reasons.str.cat([msg] * int(mask.sum()), sep="; ").where(reasons != "", msg),
        )

    for col in ("order_id", "order_date", "customer_id", "product_id", "store_id", "quantity", "unit_price"):
        if col in sales_df.columns:
            missing = sales_df[col].isna() | (sales_df[col].str.strip() == "")
            add_reason(missing, f"missing_{col}")

    qty = pd.to_numeric(sales_df.get("quantity"), errors="coerce")
    price = pd.to_numeric(sales_df.get("unit_price"), errors="coerce")
    discount = pd.to_numeric(sales_df.get("discount", "0"), errors="coerce").fillna(0)
    parsed_date = pd.to_datetime(sales_df.get("order_date"), errors="coerce")

    add_reason(qty.isna() | (qty <= 0), "invalid_quantity")
    add_reason(price.isna() | (price < 0), "invalid_unit_price")
    add_reason(discount < 0, "negative_discount")
    add_reason(parsed_date.isna(), "invalid_order_date")

    valid_cust = set(customers_df["customer_id"].dropna().str.strip())
    valid_prod = set(products_df["product_id"].dropna().str.strip())
    valid_store = set(stores_df["store_id"].dropna().str.strip())

    add_reason(~sales_df["customer_id"].fillna("").str.strip().isin(valid_cust), "broken_customer_ref")
    add_reason(~sales_df["product_id"].fillna("").str.strip().isin(valid_prod), "broken_product_ref")
    add_reason(~sales_df["store_id"].fillna("").str.strip().isin(valid_store), "broken_store_ref")

    rejected_mask = reasons != ""
    rejected = sales_df.loc[rejected_mask].copy()
    rejected["rejection_reason"] = reasons.loc[rejected_mask]
    valid = sales_df.loc[~rejected_mask].copy()
    return valid, rejected