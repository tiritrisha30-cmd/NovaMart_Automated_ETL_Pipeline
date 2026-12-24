import mysql.connector
import pandas as pd


def get_connection(mysql_cfg: dict):
    return mysql.connector.connect(
        host=mysql_cfg["host"],
        port=mysql_cfg.get("port", 3306),
        database=mysql_cfg["database"],
        user=mysql_cfg["user"],
        password=mysql_cfg["password"],
    )


def upsert_dimensions(conn, customers_df, products_df, stores_df):
    cur = conn.cursor()
    for _, r in customers_df.drop_duplicates("customer_id").iterrows():
        cur.execute(
            "INSERT INTO customers (customer_id, customer_name, email, city) VALUES (%s,%s,%s,%s) ON DUPLICATE KEY UPDATE customer_name=VALUES(customer_name), email=VALUES(email), city=VALUES(city)",
            (r.get("customer_id"), r.get("customer_name"), r.get("email"), r.get("city")),
        )
    for _, r in products_df.drop_duplicates("product_id").iterrows():
        price = pd.to_numeric(r.get("unit_price"), errors="coerce")
        cur.execute(
            "INSERT INTO products (product_id, product_name, category, unit_price) VALUES (%s,%s,%s,%s) ON DUPLICATE KEY UPDATE product_name=VALUES(product_name), category=VALUES(category), unit_price=VALUES(unit_price)",
            (r.get("product_id"), r.get("product_name"), r.get("category"), None if pd.isna(price) else float(price)),
        )
    for _, r in stores_df.drop_duplicates("store_id").iterrows():
        cur.execute(
            "INSERT INTO stores (store_id, store_name, region, city) VALUES (%s,%s,%s,%s) ON DUPLICATE KEY UPDATE store_name=VALUES(store_name), region=VALUES(region), city=VALUES(city)",
            (r.get("store_id"), r.get("store_name"), r.get("region"), r.get("city")),
        )
    conn.commit()
    cur.close()


def load_sales_incremental(conn, sales_df, batch_name: str, run_id: str):
    cur = conn.cursor()
    inserted = skipped = 0
    sql = "INSERT IGNORE INTO fact_sales_orders (order_id,order_date,customer_id,product_id,store_id,quantity,unit_price,discount,gross_sales,net_sales,batch_name,run_id) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"
    for _, r in sales_df.iterrows():
        cur.execute(
            sql,
            (
                r["order_id"],
                r["order_date"],
                r["customer_id"],
                r["product_id"],
                r["store_id"],
                int(r["quantity"]),
                float(r["unit_price"]),
                float(r["discount"]),
                float(r["gross_sales"]),
                float(r["net_sales"]),
                batch_name,
                run_id,
            ),
        )
        if cur.rowcount == 1:
            inserted += 1
        else:
            skipped += 1
    conn.commit()
    cur.close()
    return inserted, skipped


def log_run_status(conn, run_id, batch_name, status, metrics, error_message=None):
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO etl_run_log (run_id,batch_name,status,rows_read,rows_valid,rows_rejected,rows_inserted,rows_skipped_duplicate,error_message,ended_at) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,CURRENT_TIMESTAMP) ON DUPLICATE KEY UPDATE status=VALUES(status), rows_read=VALUES(rows_read), rows_valid=VALUES(rows_valid), rows_rejected=VALUES(rows_rejected), rows_inserted=VALUES(rows_inserted), rows_skipped_duplicate=VALUES(rows_skipped_duplicate), error_message=VALUES(error_message), ended_at=CURRENT_TIMESTAMP",
        (
            run_id,
            batch_name,
            status,
            metrics.get("rows_read", 0),
            metrics.get("rows_valid", 0),
            metrics.get("rows_rejected", 0),
            metrics.get("rows_inserted", 0),
            metrics.get("rows_skipped_duplicate", 0),
            error_message,
        ),
    )
    conn.commit()
    cur.close()