
USE novamart_etl_db;

CREATE TABLE IF NOT EXISTS sales (
    order_id VARCHAR(30) PRIMARY KEY,
    order_date DATE,
    customer_id VARCHAR(20),
    product_id VARCHAR(20),
    quantity INT,
    unit_price DECIMAL(12,2),
    discount DECIMAL(12,2),
    store_id VARCHAR(20),
    gross_sales DECIMAL(14,2),
    net_sales DECIMAL(14,2),

    CONSTRAINT fk_sales_customer
        FOREIGN KEY (customer_id)
        REFERENCES customers(customer_id),

    CONSTRAINT fk_sales_product
        FOREIGN KEY (product_id)
        REFERENCES products(product_id),

    CONSTRAINT fk_sales_store
        FOREIGN KEY (store_id)
        REFERENCES stores(store_id)
);

DESCRIBE sales;
