USE credit_risk_analysis;

-- ============================================
-- BASIC QUERIES
-- ============================================

-- Query 1: Retrieve all records from loan_data table
SELECT *
FROM loan_applications;


-- Query 2: Display loan applications with contract type and status
SELECT
    SK_ID_CURR,
    NAME_CONTRACT_TYPE,
    NAME_CONTRACT_STATUS
FROM loan_applications;


-- Query 3: Retrieve all Approved applications
SELECT *
FROM loan_applications
WHERE NAME_CONTRACT_STATUS = 'Approved';


-- Query 4: Retrieve all Refused applications
SELECT *
FROM loan_applications
WHERE NAME_CONTRACT_STATUS = 'Refused';


-- Query 5: Retrieve applications belonging to Repeater clients
SELECT *
FROM loan_applications
WHERE NAME_CLIENT_TYPE = 'Repeater';


-- ============================================
-- AGGREGATION QUERIES
-- ============================================

-- Query 6: Total number of loan applications
SELECT
    COUNT(*) AS total_loan_applications
FROM loan_applications;


-- Query 7: Total credit amount across all applications
SELECT
    ROUND(SUM(AMT_CREDIT), 2) AS total_credit_amount
FROM loan_applications;


-- Query 8: Average loan application amount
SELECT
    ROUND(AVG(AMT_APPLICATION), 2) AS average_application_amount
FROM loan_applications;


-- Query 9: Number of applications for each contract status
SELECT
    NAME_CONTRACT_STATUS,
    COUNT(*) AS total_applications
FROM loan_applications
GROUP BY NAME_CONTRACT_STATUS
ORDER BY total_applications DESC;


-- Query 10: Average annuity amount for each contract type
SELECT
    NAME_CONTRACT_TYPE,
    ROUND(AVG(AMT_ANNUITY), 2) AS average_annuity_amount
FROM loan_applications
GROUP BY NAME_CONTRACT_TYPE
ORDER BY average_annuity_amount DESC;


-- ============================================
-- FILTERING AND GROUPING QUERIES
-- ============================================

-- Query 11: Applications with credit amount greater than 500,000
SELECT
    SK_ID_CURR,
    NAME_CONTRACT_TYPE,
    NAME_CONTRACT_STATUS,
    AMT_CREDIT
FROM loan_applications
WHERE AMT_CREDIT > 500000
ORDER BY AMT_CREDIT DESC;


-- Query 12: Applications with down payment greater than 50,000
SELECT
    SK_ID_CURR,
    NAME_CONTRACT_TYPE,
    AMT_DOWN_PAYMENT
FROM loan_applications
WHERE AMT_DOWN_PAYMENT > 50000
ORDER BY AMT_DOWN_PAYMENT DESC;


-- Query 13: Number of applications for each client type
SELECT
    NAME_CLIENT_TYPE,
    COUNT(*) AS total_applications
FROM loan_applications
GROUP BY NAME_CLIENT_TYPE
ORDER BY total_applications DESC;


-- Query 14: Average credit amount for each contract status
SELECT
    NAME_CONTRACT_STATUS,
    ROUND(AVG(AMT_CREDIT), 2) AS average_credit_amount
FROM loan_applications
GROUP BY NAME_CONTRACT_STATUS
ORDER BY average_credit_amount DESC;


-- Query 15: Top 5 product combinations by application count
SELECT
    PRODUCT_COMBINATION,
    COUNT(*) AS total_applications
FROM loan_applications
GROUP BY PRODUCT_COMBINATION
ORDER BY total_applications DESC
LIMIT 5;


-- ============================================
-- FINANCIAL TRACKING QUERIES
-- ============================================

-- Query 16: Total credit amount for Approved and Refused applications
SELECT
    NAME_CONTRACT_STATUS,
    ROUND(SUM(AMT_CREDIT), 2) AS total_credit_amount
FROM loan_applications
WHERE NAME_CONTRACT_STATUS IN ('Approved', 'Refused')
GROUP BY NAME_CONTRACT_STATUS
ORDER BY NAME_CONTRACT_STATUS;


-- Query 17: Top 3 contract types by average credit amount
SELECT
    NAME_CONTRACT_TYPE,
    ROUND(AVG(AMT_CREDIT), 2) AS average_credit_amount
FROM loan_applications
GROUP BY NAME_CONTRACT_TYPE
ORDER BY average_credit_amount DESC
LIMIT 3;


-- Query 18: Total application amount for each payment type
SELECT
    NAME_PAYMENT_TYPE,
    ROUND(SUM(AMT_APPLICATION), 2) AS total_application_amount
FROM loan_applications
GROUP BY NAME_PAYMENT_TYPE
ORDER BY total_application_amount DESC;


-- Query 19: Top 5 seller industries by total credit amount
SELECT
    NAME_SELLER_INDUSTRY,
    ROUND(SUM(AMT_CREDIT), 2) AS total_credit_amount
FROM loan_applications
GROUP BY NAME_SELLER_INDUSTRY
ORDER BY total_credit_amount DESC
LIMIT 5;


-- Query 20: Approval percentage for each contract type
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
        ) * 100.0 / COUNT(*),
        2
    ) AS approval_percentage
FROM loan_applications
GROUP BY NAME_CONTRACT_TYPE
ORDER BY approval_percentage DESC;