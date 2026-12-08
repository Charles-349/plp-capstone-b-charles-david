
-- Query 1: Monthly successful transaction performance
SELECT
    strftime('%Y-%m', txn_date) AS transaction_month,
    COUNT(*) AS total_transactions,
    COUNT(DISTINCT user_id) AS unique_customers,
    ROUND(SUM(amount_kes), 2) AS total_transaction_value
FROM transactions
WHERE txn_status = 'Successful'
GROUP BY strftime('%Y-%m', txn_date)
ORDER BY transaction_month;


-- Query 2: Product performance using GROUP BY and HAVING
SELECT
    product,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_kes), 2) AS total_transaction_value,
    ROUND(AVG(amount_kes), 2) AS average_transaction_amount
FROM transactions
WHERE txn_status = 'Successful'
GROUP BY product
HAVING COUNT(*) > 1000
ORDER BY total_transaction_value DESC;


-- Query 3: Acquisition channel performance using JOIN
SELECT
    u.acquisition_channel,
    COUNT(t.txn_id) AS total_transactions,
    COUNT(DISTINCT u.user_id) AS unique_customers,
    ROUND(SUM(t.amount_kes), 2) AS total_transaction_value,
    ROUND(AVG(t.amount_kes), 2) AS average_transaction_amount
FROM users AS u
INNER JOIN transactions AS t
    ON u.user_id = t.user_id
WHERE t.txn_status = 'Successful'
GROUP BY u.acquisition_channel
ORDER BY total_transaction_value DESC;


-- Query 4: Transaction status by payment channel
SELECT
    payment_channel,
    txn_status,
    COUNT(*) AS transaction_count,
    ROUND(
        100.0 * COUNT(*) /
        SUM(COUNT(*)) OVER (PARTITION BY payment_channel), 2
    ) AS status_percentage
FROM transactions
GROUP BY payment_channel, txn_status
ORDER BY payment_channel, transaction_count DESC;


-- Query 5: Rank customers by successful transaction value
WITH customer_value AS (
    SELECT
        user_id,
        COUNT(*) AS total_transactions,
        ROUND(SUM(amount_kes), 2) AS total_transaction_value
    FROM transactions
    WHERE txn_status = 'Successful'
    GROUP BY user_id
)
SELECT
    user_id,
    total_transactions,
    total_transaction_value,
    RANK() OVER (
        ORDER BY total_transaction_value DESC
    ) AS customer_rank
FROM customer_value
ORDER BY customer_rank
LIMIT 10;
