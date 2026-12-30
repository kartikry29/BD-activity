-- E-Commerce Customer Behavior & Sales Analytics Using Hadoop
CREATE DATABASE IF NOT EXISTS ecommerce_db;
USE ecommerce_db;

-- Schema deliberately includes all eight fields from sales_data.csv.
CREATE EXTERNAL TABLE IF NOT EXISTS sales_records (
    order_id STRING,
    customer_id STRING,
    category STRING,
    product STRING,
    quantity INT,
    price DOUBLE,
    order_date STRING,
    city STRING
)
ROW FORMAT SERDE 'org.apache.hadoop.hive.serde2.OpenCSVSerde'
WITH SERDEPROPERTIES ("separatorChar"=",", "quoteChar"="\"", "escapeChar"="\\")
STORED AS TEXTFILE
LOCATION '/ecommerce/raw/'
TBLPROPERTIES ("skip.header.line.count"="1");

-- Query 1: Top five revenue-generating categories.
SELECT category,
       ROUND(SUM(quantity * price), 2) AS total_revenue,
       COUNT(DISTINCT order_id) AS total_orders
FROM sales_records
WHERE quantity > 0 AND price > 0
GROUP BY category
ORDER BY total_revenue DESC
LIMIT 5;

-- Query 2: City-wise customer demand.
SELECT city,
       COUNT(DISTINCT customer_id) AS unique_customers,
       SUM(quantity) AS units_sold
FROM sales_records
WHERE quantity > 0 AND price > 0
GROUP BY city
ORDER BY units_sold DESC;

-- Query 3: Peak purchasing hours (expects timestamp format yyyy-MM-dd HH:mm:ss).
SELECT SUBSTR(order_date, 12, 2) AS order_hour,
       COUNT(*) AS order_count
FROM sales_records
WHERE quantity > 0 AND price > 0
GROUP BY SUBSTR(order_date, 12, 2)
ORDER BY order_count DESC;

-- Query 4: Repeat-customer indicator.
SELECT customer_id, COUNT(DISTINCT order_id) AS order_count
FROM sales_records
GROUP BY customer_id
HAVING COUNT(DISTINCT order_id) > 1
ORDER BY order_count DESC;
