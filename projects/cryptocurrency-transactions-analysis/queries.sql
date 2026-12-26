-- Cryptocurrency Transactions Analysis (SQL)
-- Table: crypto_transactions

-- 1) Transaction value and share by coin
SELECT coin,
       COUNT(*) AS transactions,
       ROUND(SUM(quantity * price_usd), 2) AS total_value_usd
FROM crypto_transactions
GROUP BY coin
ORDER BY total_value_usd DESC;

-- 2) Buy vs Sell flow
SELECT transaction_type,
       COUNT(*) AS transactions,
       ROUND(SUM(quantity * price_usd), 2) AS total_value_usd,
       ROUND(AVG(quantity * price_usd), 2) AS avg_value_usd
FROM crypto_transactions
GROUP BY transaction_type;

-- 3) Monthly transaction trend
SELECT SUBSTR(date, 1, 7) AS month,
       COUNT(*) AS transactions,
       ROUND(SUM(quantity * price_usd), 2) AS total_value_usd
FROM crypto_transactions
GROUP BY month
ORDER BY month;

-- 4) Top 5 wallets by transaction value
SELECT wallet_id,
       COUNT(*) AS transactions,
       ROUND(SUM(quantity * price_usd), 2) AS total_value_usd
FROM crypto_transactions
GROUP BY wallet_id
ORDER BY total_value_usd DESC
LIMIT 5;

-- 5) Large transactions (above USD 50,000)
SELECT transaction_id, date, coin, transaction_type, quantity, price_usd,
       ROUND(quantity * price_usd, 2) AS value_usd
FROM crypto_transactions
WHERE quantity * price_usd > 50000
ORDER BY value_usd DESC;
