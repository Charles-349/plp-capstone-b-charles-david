
-- PesaPap Mobile Money Analytics
-- SQL business analysis queries
-- Database: SQLite
-- Tables: users, transactions, experiment

-- 1. Monthly successful transaction performance
SELECT
    strftime('%Y-%m', txn_date) AS transaction_month,
    COUNT(*) AS total_transactions,
    COUNT(DISTINCT user_id) AS unique_customers,
    ROUND(SUM(amount_kes), 2) AS successful_transaction_value
FROM transactions
WHERE txn_status = 'Successful'
GROUP BY strftime('%Y-%m', txn_date)
ORDER BY transaction_month;


-- 2. Product performance using GROUP BY and HAVING
SELECT
    product,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_kes), 2) AS successful_transaction_value,
    ROUND(AVG(amount_kes), 2) AS average_transaction_amount
FROM transactions
WHERE txn_status = 'Successful'
GROUP BY product
HAVING COUNT(*) > 1000
ORDER BY successful_transaction_value DESC;


-- 3. Acquisition channel performance using INNER JOIN
SELECT
    u.acquisition_channel,
    COUNT(t.txn_id) AS total_transactions,
    COUNT(DISTINCT u.user_id) AS unique_customers,
    ROUND(SUM(t.amount_kes), 2) AS successful_transaction_value,
    ROUND(AVG(t.amount_kes), 2) AS average_transaction_amount
FROM users AS u
INNER JOIN transactions AS t
    ON u.user_id = t.user_id
WHERE t.txn_status = 'Successful'
GROUP BY u.acquisition_channel
ORDER BY successful_transaction_value DESC;


-- 4. Transaction status performance by payment channel
SELECT
    payment_channel,
    txn_status,
    COUNT(*) AS total_transactions,
    ROUND(
        COUNT(*) * 100.0 /
        SUM(COUNT(*)) OVER (PARTITION BY payment_channel),
        2
    ) AS status_percentage
FROM transactions
GROUP BY payment_channel, txn_status
ORDER BY payment_channel, total_transactions DESC;


-- 5. Rank customers by successful transaction value
-- Uses the RANK() window function.
SELECT
    user_id,
    total_transactions,
    total_transaction_value,
    RANK() OVER (
        ORDER BY total_transaction_value DESC
    ) AS customer_rank
FROM (
    SELECT
        user_id,
        COUNT(*) AS total_transactions,
        ROUND(SUM(amount_kes), 2) AS total_transaction_value
    FROM transactions
    WHERE txn_status = 'Successful'
    GROUP BY user_id
) AS customer_summary
ORDER BY customer_rank
LIMIT 10;
