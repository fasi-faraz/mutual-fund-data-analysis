-- Query 1: Top 5 mutual funds by AUM

SELECT
    scheme_name,
    fund_house,
    category,
    aum_crore
FROM fact_performance
ORDER BY aum_crore DESC
LIMIT 5;

-- Query 2: Average NAV per month

SELECT
    d.year,
    d.month,
    d.month_name,
    ROUND(AVG(n.nav), 2) AS average_nav
FROM fact_nav n
JOIN dim_date d
    ON n.date_id = d.date_id
GROUP BY
    d.year,
    d.month,
    d.month_name
ORDER BY
    d.year,
    d.month;


    -- Query 3: SIP transactions by year

SELECT
    d.year,
    COUNT(*) AS total_sip_transactions,
    ROUND(SUM(t.amount_inr), 2) AS total_sip_amount
FROM fact_transactions t
JOIN dim_date d
    ON t.transaction_date_id = d.date_id
WHERE t.transaction_type = 'SIP'
GROUP BY d.year
ORDER BY d.year;

-- Query 4: Transactions by state

SELECT
    state,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_transaction_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_transactions DESC;

-- Query 5: Funds with expense ratio below 1%

SELECT
    scheme_name,
    fund_house,
    category,
    expense_ratio_pct
FROM dim_fund
WHERE expense_ratio_pct < 1.0
ORDER BY expense_ratio_pct ASC;

-- Query 6: Top 5 fund houses by total AUM
SELECT
    fund_house,
    ROUND(SUM(aum_crore), 2) AS total_aum_crore
FROM fact_aum
GROUP BY fund_house
ORDER BY total_aum_crore DESC
LIMIT 5;

-- Query 7: Monthly SIP transaction analysis
SELECT
    d.year,
    d.month,
    d.month_name,
    COUNT(*) AS total_sip_transactions,
    ROUND(SUM(t.amount_inr), 2) AS total_sip_amount
FROM fact_transactions t
JOIN dim_date d
    ON t.transaction_date_id = d.date_id
WHERE t.transaction_type = 'SIP'
GROUP BY d.year, d.month, d.month_name
ORDER BY d.year, d.month;

-- Query 8: Transaction types distribution
SELECT
    transaction_type,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_amount
FROM fact_transactions
GROUP BY transaction_type
ORDER BY total_transactions DESC;

-- Query 9: Top 5 states by transaction amount
SELECT
    state,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_amount DESC
LIMIT 5;

-- Query 10: Average transaction amount by transaction type
SELECT
    transaction_type,
    COUNT(*) AS total_transactions,
    ROUND(AVG(amount_inr), 2) AS average_transaction_amount
FROM fact_transactions
GROUP BY transaction_type
ORDER BY average_transaction_amount DESC;