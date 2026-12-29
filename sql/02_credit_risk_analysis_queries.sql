USE credit_risk_analysis;

SELECT
    COUNT(*) AS total_loan_applications
FROM loan_applications;

-- Query 2: Total unique customers

SELECT
    COUNT(DISTINCT SK_ID_CURR) AS unique_customers
FROM loan_applications;

-- Query 3: Application status distribution

SELECT
    NAME_CONTRACT_STATUS,
    COUNT(*) AS total_applications
FROM loan_applications
GROUP BY NAME_CONTRACT_STATUS
ORDER BY total_applications DESC;

-- Query 4: Contract type distribution

SELECT
    NAME_CONTRACT_TYPE,
    COUNT(*) AS total_applications
FROM loan_applications
GROUP BY NAME_CONTRACT_TYPE
ORDER BY total_applications DESC;

-- Query 5: Approval rate by contract type

SELECT
    NAME_CONTRACT_TYPE,
    COUNT(*) AS total_applications,
    SUM(
        CASE
            WHEN NAME_CONTRACT_STATUS = 'Approved' THEN 1
            ELSE 0
        END
    ) AS approved_applications,
    ROUND(
        SUM(
            CASE
                WHEN NAME_CONTRACT_STATUS = 'Approved' THEN 1
                ELSE 0
            END
        ) * 100.0 / COUNT(*), 2
    ) AS approval_rate
FROM loan_applications
GROUP BY NAME_CONTRACT_TYPE
ORDER BY approval_rate DESC;

-- Query 6: Refusal rate by contract type

SELECT
    NAME_CONTRACT_TYPE,
    COUNT(*) AS total_applications,
    SUM(
        CASE
            WHEN NAME_CONTRACT_STATUS = 'Refused' THEN 1
            ELSE 0
        END
    ) AS refused_applications,
    ROUND(
        SUM(
            CASE
                WHEN NAME_CONTRACT_STATUS = 'Refused' THEN 1
                ELSE 0
            END
        ) * 100.0 / COUNT(*), 2
    ) AS refusal_rate
FROM loan_applications
GROUP BY NAME_CONTRACT_TYPE
ORDER BY refusal_rate DESC;

-- Query 7: Average application amount by contract type

SELECT
    NAME_CONTRACT_TYPE,
    COUNT(AMT_APPLICATION) AS total_records,
    ROUND(AVG(AMT_APPLICATION), 2) AS average_application_amount
FROM loan_applications
GROUP BY NAME_CONTRACT_TYPE
ORDER BY average_application_amount DESC;

-- Query 8: Average credit amount by application status

SELECT
    NAME_CONTRACT_STATUS,
    COUNT(AMT_CREDIT) AS total_records,
    ROUND(AVG(AMT_CREDIT), 2) AS average_credit_amount
FROM loan_applications
GROUP BY NAME_CONTRACT_STATUS
ORDER BY average_credit_amount DESC;

-- Query 9: Average annuity by contract type

SELECT
    NAME_CONTRACT_TYPE,
    COUNT(AMT_ANNUITY) AS available_records,
    ROUND(AVG(AMT_ANNUITY), 2) AS average_annuity
FROM loan_applications
GROUP BY NAME_CONTRACT_TYPE
ORDER BY average_annuity DESC;

-- Query 10: Average goods price by contract type

SELECT
    NAME_CONTRACT_TYPE,
    COUNT(AMT_GOODS_PRICE) AS available_records,
    ROUND(AVG(AMT_GOODS_PRICE), 2) AS average_goods_price
FROM loan_applications
GROUP BY NAME_CONTRACT_TYPE
ORDER BY average_goods_price DESC;

-- Query 11: Approval rate by client type

SELECT
    NAME_CLIENT_TYPE,
    COUNT(*) AS total_applications,
    SUM(
        CASE
            WHEN NAME_CONTRACT_STATUS = 'Approved' THEN 1
            ELSE 0
        END
    ) AS approved_applications,
    ROUND(
        SUM(
            CASE
                WHEN NAME_CONTRACT_STATUS = 'Approved' THEN 1
                ELSE 0
            END
        ) * 100.0 / COUNT(*),
        2
    ) AS approval_rate
FROM loan_applications
GROUP BY NAME_CLIENT_TYPE
ORDER BY approval_rate DESC;

-- Query 12: Application status by client type

SELECT
    NAME_CLIENT_TYPE,
    NAME_CONTRACT_STATUS,
    COUNT(*) AS total_applications
FROM loan_applications
GROUP BY
    NAME_CLIENT_TYPE,
    NAME_CONTRACT_STATUS
ORDER BY
    NAME_CLIENT_TYPE,
    total_applications DESC;
-- Query 13: Approval rate by portfolio

SELECT
    NAME_PORTFOLIO,
    COUNT(*) AS total_applications,
    SUM(
        CASE
            WHEN NAME_CONTRACT_STATUS = 'Approved' THEN 1
            ELSE 0
        END
    ) AS approved_applications,
    ROUND(
        SUM(
            CASE
                WHEN NAME_CONTRACT_STATUS = 'Approved' THEN 1
                ELSE 0
            END
        ) * 100.0 / COUNT(*),
        2
    ) AS approval_rate
FROM loan_applications
GROUP BY NAME_PORTFOLIO
ORDER BY approval_rate DESC;

-- Query 14: Approval rate by channel type

SELECT
    CHANNEL_TYPE,
    COUNT(*) AS total_applications,
    SUM(
        CASE
            WHEN NAME_CONTRACT_STATUS = 'Approved' THEN 1
            ELSE 0
        END
    ) AS approved_applications,
    ROUND(
        SUM(
            CASE
                WHEN NAME_CONTRACT_STATUS = 'Approved' THEN 1
                ELSE 0
            END
        ) * 100.0 / COUNT(*),
        2
    ) AS approval_rate
FROM loan_applications
GROUP BY CHANNEL_TYPE
ORDER BY approval_rate DESC;

-- Query 15: Approval rate by yield group

SELECT
    NAME_YIELD_GROUP,
    COUNT(*) AS total_applications,
    SUM(
        CASE
            WHEN NAME_CONTRACT_STATUS = 'Approved' THEN 1
            ELSE 0
        END
    ) AS approved_applications,
    ROUND(
        SUM(
            CASE
                WHEN NAME_CONTRACT_STATUS = 'Approved' THEN 1
                ELSE 0
            END
        ) * 100.0 / COUNT(*),
        2
    ) AS approval_rate
FROM loan_applications
GROUP BY NAME_YIELD_GROUP
ORDER BY approval_rate DESC;

-- Query 16: Approval rate by payment type

SELECT
    NAME_PAYMENT_TYPE,
    COUNT(*) AS total_applications,
    SUM(
        CASE
            WHEN NAME_CONTRACT_STATUS = 'Approved' THEN 1
            ELSE 0
        END
    ) AS approved_applications,
    ROUND(
        SUM(
            CASE
                WHEN NAME_CONTRACT_STATUS = 'Approved' THEN 1
                ELSE 0
            END
        ) * 100.0 / COUNT(*),
        2
    ) AS approval_rate
FROM loan_applications
GROUP BY NAME_PAYMENT_TYPE
ORDER BY approval_rate DESC;

-- Query 17: Application status by payment type

SELECT
    NAME_PAYMENT_TYPE,
    NAME_CONTRACT_STATUS,
    COUNT(*) AS total_applications
FROM loan_applications
GROUP BY
    NAME_PAYMENT_TYPE,
    NAME_CONTRACT_STATUS
ORDER BY
    NAME_PAYMENT_TYPE,
    total_applications DESC;
-- Query 18: Average application amount by client type

SELECT
    NAME_CLIENT_TYPE,
    COUNT(AMT_APPLICATION) AS available_records,
    ROUND(AVG(AMT_APPLICATION), 2) AS average_application_amount
FROM loan_applications
GROUP BY NAME_CLIENT_TYPE
ORDER BY average_application_amount DESC;

-- Query 19: Average credit amount by client type

SELECT
    NAME_CLIENT_TYPE,
    COUNT(AMT_CREDIT) AS available_records,
    ROUND(AVG(AMT_CREDIT), 2) AS average_credit_amount
FROM loan_applications
GROUP BY NAME_CLIENT_TYPE
ORDER BY average_credit_amount DESC;

-- Query 20: Overall application amount summary

SELECT
    COUNT(AMT_APPLICATION) AS available_records,
    ROUND(AVG(AMT_APPLICATION), 2) AS average_application_amount,
    MIN(AMT_APPLICATION) AS minimum_application_amount,
    MAX(AMT_APPLICATION) AS maximum_application_amount,
    ROUND(SUM(AMT_APPLICATION), 2) AS total_application_amount
FROM loan_applications;