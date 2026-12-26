-- E-Commerce SQL Analysis
-- Skills: JOIN, GROUP BY, HAVING, CTE, window functions, CASE

-- 1) Total revenue and orders by city
SELECT c.city,
       COUNT(DISTINCT o.order_id) AS total_orders,
       ROUND(SUM(oi.quantity * oi.unit_price), 2) AS total_revenue
FROM customers c
JOIN orders o ON o.customer_id = c.customer_id
JOIN order_items oi ON oi.order_id = o.order_id
GROUP BY c.city
ORDER BY total_revenue DESC;

-- 2) Top 5 products by revenue
SELECT p.product_name, p.category,
       SUM(oi.quantity) AS units_sold,
       ROUND(SUM(oi.quantity * oi.unit_price), 2) AS revenue
FROM products p
JOIN order_items oi ON oi.product_id = p.product_id
GROUP BY p.product_name, p.category
ORDER BY revenue DESC
LIMIT 5;

-- 3) Repeat customers (more than one order)
SELECT c.customer_name, COUNT(o.order_id) AS order_count
FROM customers c
JOIN orders o ON o.customer_id = c.customer_id
GROUP BY c.customer_name
HAVING COUNT(o.order_id) > 1
ORDER BY order_count DESC;

-- 4) Monthly revenue trend with running total (CTE + window function)
WITH monthly AS (
    SELECT strftime('%Y-%m', o.order_date) AS month,
           ROUND(SUM(oi.quantity * oi.unit_price), 2) AS revenue
    FROM orders o
    JOIN order_items oi ON oi.order_id = o.order_id
    GROUP BY month
)
SELECT month, revenue,
       ROUND(SUM(revenue) OVER (ORDER BY month), 2) AS running_total
FROM monthly
ORDER BY month;

-- 5) Customer value segment using CASE
SELECT c.customer_name,
       ROUND(SUM(oi.quantity * oi.unit_price), 2) AS lifetime_value,
       CASE
           WHEN SUM(oi.quantity * oi.unit_price) >= 50000 THEN 'High Value'
           WHEN SUM(oi.quantity * oi.unit_price) >= 20000 THEN 'Medium Value'
           ELSE 'Low Value'
       END AS customer_segment
FROM customers c
JOIN orders o ON o.customer_id = c.customer_id
JOIN order_items oi ON oi.order_id = o.order_id
GROUP BY c.customer_name
ORDER BY lifetime_value DESC;
