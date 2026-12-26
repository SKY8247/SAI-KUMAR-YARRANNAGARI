-- Deloitte-style customer risk analysis (SQL)
-- Table: customer_credit_data

-- 1) Delinquency rate by risk profile
SELECT risk_profile,
       COUNT(*) AS customers,
       ROUND(AVG(CASE WHEN days_past_due >= 30 THEN 1.0 ELSE 0 END) * 100, 1) AS delinquency_rate_pct,
       SUM(balance) AS total_balance
FROM customer_credit_data
GROUP BY risk_profile
ORDER BY delinquency_rate_pct DESC;

-- 2) Monthly delinquency trend
SELECT month,
       COUNT(*) AS customers,
       ROUND(AVG(CASE WHEN days_past_due >= 30 THEN 1.0 ELSE 0 END) * 100, 1) AS delinquency_rate_pct
FROM customer_credit_data
GROUP BY month
ORDER BY month;

-- 3) High-risk customers with high utilization (priority follow-up list)
SELECT customer_id, region, age_group, credit_score,
       ROUND(balance * 100.0 / credit_limit, 1) AS utilization_pct,
       days_past_due, balance
FROM customer_credit_data
WHERE credit_score < 600 OR balance * 100.0 / credit_limit >= 80
ORDER BY days_past_due DESC, balance DESC;

-- 4) Delinquency by region and age group
SELECT region, age_group,
       COUNT(*) AS customers,
       ROUND(AVG(CASE WHEN days_past_due >= 30 THEN 1.0 ELSE 0 END) * 100, 1) AS delinquency_rate_pct
FROM customer_credit_data
GROUP BY region, age_group
ORDER BY delinquency_rate_pct DESC;
