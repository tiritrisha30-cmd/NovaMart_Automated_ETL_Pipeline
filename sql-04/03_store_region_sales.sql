
USE novamart_etl_db;

-- Calculate sales by store and region

SELECT
    st.store_id,
    st.store_name,
    st.region,
    COUNT(s.order_id) AS total_orders,
    SUM(s.net_sales) AS total_net_sales
FROM sales s
INNER JOIN stores st
    ON s.store_id = st.store_id
GROUP BY
    st.store_id,
    st.store_name,
    st.region
ORDER BY total_net_sales DESC;
