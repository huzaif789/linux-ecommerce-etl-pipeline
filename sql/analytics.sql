-- 1. Total Revenue
SELECT
    SUM(revenue) AS total_revenue
FROM orders;


-- 2. Total Orders
SELECT
    COUNT(*) AS total_orders
FROM orders;


-- 3. Total Items Sold
SELECT
    SUM(quantity) AS total_items_sold
FROM orders;


-- 4. Average Order Value
SELECT
    ROUND(AVG(revenue), 2) AS average_order_value
FROM orders;


-- 5. Revenue by Product
SELECT
    product_id,
    SUM(quantity) AS items_sold,
    SUM(revenue) AS product_revenue
FROM orders
GROUP BY product_id
ORDER BY product_revenue DESC;
