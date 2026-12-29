# SQL Analysis Findings – Credit Risk Analysis

## 1. Introduction

SQL analysis was performed using MySQL to explore historical loan application records and identify meaningful patterns in application outcomes.

The cleaned dataset was imported into the MySQL database `credit_risk_analysis`, using the table `loan_applications`.

A total of 20 SQL queries were developed and executed to analyse application records, status, contract types, client types, financial amounts, product combinations, payment methods and seller industries.

All 20 predefined queries were also tested successfully through the Streamlit SQL Query Explorer.

**Important:** This analysis describes historical loan application decisions. It does not measure actual loan repayment behaviour or customer default risk.

## 2. Database Overview

| Description | Details |
|---|---|
| Database | credit_risk_analysis |
| Table | loan_applications |
| Total records | 49,896 |
| Total columns | 36 |
| Unique customer IDs | 44,471 |
| SQL queries developed | 20 |
| SQL queries executed successfully | 20 |

The database contains the cleaned loan application dataset used throughout the project.

## 3. GUVI SQL Query Coverage

The following 20 analytical questions were implemented using MySQL.

| Query | Analysis |
|---:|---|
| 1 | Retrieve all records from the loan application table |
| 2 | Display application records with contract type and status |
| 3 | Retrieve approved applications |
| 4 | Retrieve refused applications |
| 5 | Retrieve applications belonging to repeater clients |
| 6 | Calculate the total number of applications |
| 7 | Calculate the total credit amount |
| 8 | Calculate the average application amount |
| 9 | Count applications by contract status |
| 10 | Calculate average annuity by contract type |
| 11 | Retrieve applications with credit amounts above 500,000 |
| 12 | Retrieve applications with down payments above 50,000 |
| 13 | Count applications by client type |
| 14 | Calculate average credit amount by contract status |
| 15 | Identify the top five product combinations by application count |
| 16 | Calculate total credit amounts for approved and refused applications |
| 17 | Identify the top three contract types by average credit amount |
| 18 | Calculate total application amount by payment type |
| 19 | Identify the top five seller industries by total credit amount |
| 20 | Calculate approval percentage by contract type |

The actual database table name, `loan_applications`, was used in place of the generic table name in the assignment.

## 4. Overall Application Analysis

### 4.1 Total Applications and Customers

- Total applications: 49,896
- Unique customers: 44,471

The number of applications is higher than the number of unique customers, indicating that some customers have multiple application records.

### 4.2 Application Status Distribution

| Application Status | Applications |
|---|---:|
| Approved | 31,885 |
| Refused | 8,650 |
| Canceled | 8,503 |
| Unused offer | 858 |
| **Total** | **49,896** |

Approved applications account for approximately 63.90% of all records.

Refused applications account for approximately 17.33%.

Canceled applications account for approximately 17.04%, while unused offers account for approximately 1.72%.

## 5. Contract Type Analysis

### 5.1 Application Count by Contract Type

| Contract Type | Applications |
|---|---:|
| Consumer loans | 23,507 |
| Cash loans | 20,770 |
| Revolving loans | 5,611 |
| XNA | 8 |

Consumer loans represent the largest contract category.

### 5.2 Approval Rate by Contract Type

| Contract Type | Approval Rate |
|---|---:|
| Consumer loans | 85.71% |
| Revolving loans | 50.56% |
| Cash loans | 42.85% |
| XNA | 0% |

Consumer loans recorded the highest approval rate among the main contract categories.

### 5.3 Refusal Rate by Contract Type

| Contract Type | Refusal Rate |
|---|---:|
| Revolving loans | 25.84% |
| Cash loans | 22.79% |
| Consumer loans | 10.49% |
| XNA | 0% |

Revolving loans recorded the highest refusal rate among the main contract categories.

## 6. Financial Analysis by Contract Type

### 6.1 Average Application Amount

| Contract Type | Average Application Amount |
|---|---:|
| Cash loans | 273,291.74 |
| Revolving loans | 99,251.77 |
| Consumer loans | 94,002.15 |
| XNA | 0 |

### 6.2 Average Credit Amount by Application Status

| Application Status | Average Credit Amount |
|---|---:|
| Refused | 358,188.65 |
| Approved | 194,728.26 |
| Unused offer | 68,814.35 |
| Canceled | 6,941.80 |

Refused applications recorded the highest average credit amount.

### 6.3 Average Annuity by Contract Type

| Contract Type | Average Annuity |
|---|---:|
| Cash loans | 26,074.52 |
| Revolving loans | 11,284.14 |
| Consumer loans | 10,135.92 |
| XNA | Not available |

### 6.4 Average Goods Price by Contract Type

| Contract Type | Average Goods Price |
|---|---:|
| Cash loans | 437,207.84 |
| Revolving loans | 199,151.79 |
| Consumer loans | 94,174.42 |
| XNA | Not available |

## 7. Client Type Analysis

### 7.1 Approval Rate by Client Type

| Client Type | Total Applications | Approved | Approval Rate |
|---|---:|---:|---:|
| New | 9,545 | 8,944 | 93.70% |
| Refreshed | 4,221 | 3,110 | 73.68% |
| Repeater | 36,073 | 19,814 | 54.93% |
| XNA | 57 | 17 | 29.82% |

New clients recorded the highest approval rate, while repeater clients represented the largest application group.

### 7.2 Client Type by Application Status

| Client Type | Approved | Refused | Canceled | Unused Offer |
|---|---:|---:|---:|---:|
| New | 8,944 | 407 | 113 | 81 |
| Refreshed | 3,110 | 479 | 524 | 108 |
| Repeater | 19,814 | 7,752 | 7,839 | 668 |
| XNA | 17 | 12 | 27 | 1 |

## 8. Portfolio Analysis

### Approval Rate by Portfolio

| Portfolio | Total Applications | Approved | Approval Rate |
|---|---:|---:|---:|
| POS | 22,264 | 20,139 | 90.46% |
| Cars | 14 | 10 | 71.43% |
| Cash | 12,914 | 8,899 | 68.91% |
| Cards | 4,209 | 2,837 | 67.40% |
| XNA | 10,495 | 0 | 0% |

POS recorded the highest approval rate among the listed portfolios.

The Cars category contains only 14 applications, so its result should be interpreted cautiously.

## 9. Distribution Channel Analysis

### Approval Rate by Channel

| Channel | Total Applications | Approved | Approval Rate |
|---|---:|---:|---:|
| Stone | 6,811 | 6,102 | 89.59% |
| Regional / Local | 3,563 | 3,165 | 88.83% |
| Country-wide | 15,896 | 12,871 | 80.97% |
| Contact center | 675 | 524 | 77.63% |
| Car dealer | 17 | 13 | 76.47% |
| AP+ | 1,636 | 901 | 55.07% |
| Channel of corporate sales | 276 | 112 | 40.58% |
| Credit and cash offices | 21,022 | 8,197 | 38.99% |

Stone and Regional / Local recorded the highest observed approval rates.

Credit and cash offices recorded the lowest approval rate among the listed channels.

## 10. Yield Group Analysis

### Approval Rate by Yield Group

| Yield Group | Total Applications | Approved | Approval Rate |
|---|---:|---:|---:|
| High | 10,804 | 9,186 | 85.02% |
| Middle | 11,578 | 9,800 | 84.64% |
| Low Normal | 9,857 | 7,755 | 78.68% |
| Low Action | 2,953 | 2,307 | 78.12% |
| XNA | 14,704 | 2,837 | 19.29% |

High and Middle yield groups recorded relatively higher approval rates.

## 11. Payment Type Analysis

### 11.1 Approval Rate by Payment Type

| Payment Type | Total Applications | Approved | Approval Rate |
|---|---:|---:|---:|
| Non-cash from your account | 286 | 251 | 87.76% |
| Cash through the bank | 32,084 | 25,296 | 78.84% |
| Cashless from employer | 35 | 23 | 65.71% |
| XNA | 17,491 | 6,315 | 36.10% |

### 11.2 Payment Type by Application Status

| Payment Type | Approved | Refused | Canceled | Unused Offer |
|---|---:|---:|---:|---:|
| Cash through bank | 25,296 | 5,880 | 66 | 842 |
| Cashless from employer | 23 | 11 | 0 | 1 |
| Non-cash from account | 251 | 34 | 0 | 1 |
| XNA | 6,315 | 2,725 | 8,437 | 14 |

The payment-type analysis shows differences in application outcomes across payment categories.

## 12. Application Amount by Client Type

| Client Type | Average Application Amount | Total Applications |
|---|---:|---:|
| Repeater | 185,554.69 | 36,073 |
| Refreshed | 171,411.95 | 4,221 |
| XNA | 134,642.97 | 57 |
| New | 106,669.54 | 9,545 |

Repeater clients recorded the highest average application amount.

## 13. Credit Amount by Client Type

| Client Type | Average Credit Amount | Total Applications |
|---|---:|---:|
| Repeater | 210,558.66 | 36,073 |
| Refreshed | 190,549.03 | 4,221 |
| XNA | 146,212.71 | 57 |
| New | 106,567.52 | 9,545 |

Repeater clients recorded the highest average credit amount among the listed client types.

## 14. Overall Application Amount Summary

| Metric | Value |
|---|---:|
| Available records | 49,896 |
| Average application amount | 169,209.55 |
| Minimum application amount | 0 |
| Maximum application amount | 3,826,372.50 |
| Total application amount | 8,442,879,580.53 |

## 15. Key SQL Business Insights

1. The dataset contains 49,896 applications from 44,471 unique customers.
2. Approved applications represent approximately 63.90% of the records.
3. Consumer loans have the highest approval rate among the main contract types.
4. New clients have a higher observed approval rate than refreshed and repeater clients.
5. POS portfolio applications show a high approval rate.
6. Approval rates vary across distribution channels.
7. High and Middle yield groups show relatively higher approval rates.
8. Repeater clients have the highest average application and credit amounts.
9. Refused applications have the highest average credit amount among application statuses.
10. Payment type categories show different application outcome distributions.

## 16. Business Recommendations

- Investigate the reasons behind the lower observed approval rates for cash and revolving loan applications.
- Review application patterns among different client types.
- Evaluate distribution channel performance using both approval rates and application volumes.
- Examine high-value refused applications to understand their associated characteristics.
- Consider sample sizes when comparing smaller categories.
- Use verified repayment and default information for future credit-risk modelling.

These recommendations are based on descriptive application patterns and do not establish causal relationships.

## 17. Limitations

1. Application status represents historical application outcomes, not actual repayment or default behaviour.
2. The dataset does not contain a verified repayment/default indicator.
3. The supplied dataset does not contain the required age, income, education, occupation and employment fields for demographic analysis.
4. Some categories have small sample sizes, which limits the reliability of their approval rates.
5. XNA values require careful interpretation.
6. The CSV and JSON datasets were combined using row indexes, without independent row-level identifier verification.
7. Average values may be influenced by extreme financial amounts.
8. The observed relationships do not establish causation.

## 18. SQL and Dashboard Testing

The SQL analysis was integrated into the Streamlit application through the SQL Query Explorer.

Testing performed:

- MySQL database connection verified successfully.
- The dashboard connected to the `loan_applications` table.
- All 20 predefined SQL queries executed successfully through the SQL Query Explorer.
- Query results were displayed in the dashboard.
- Dashboard filters and analytical sections were reviewed.

The SQL Query Explorer provides an interactive way to execute predefined analytical queries and inspect their results.

## 19. Conclusion

The SQL analysis provided structured insights into application outcomes, contract types, customer categories, portfolios, distribution channels, yield groups, payment types and financial amounts.

The 20 SQL queries helped identify patterns and generate business-oriented findings from the cleaned dataset.

The SQL findings were also used to support the interactive Streamlit dashboard.

The analysis describes historical loan application decisions and should not be interpreted as a direct measurement of loan repayment performance or default risk.
