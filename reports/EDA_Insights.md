# Exploratory Data Analysis (EDA) Insights

## 1. Project Overview

This document presents the Exploratory Data Analysis (EDA) performed for the Credit Risk Analysis project.

The analysis explores loan application patterns, application outcomes, customer types, loan categories, distribution channels, payment methods and financial variables.

The objective is to identify patterns in historical loan application decisions and provide meaningful business insights.

**Important:** Application approval and refusal are historical application outcomes. They do not represent actual loan repayment or default behaviour.

## 2. Dataset Overview

| Description | Details |
|---|---:|
| Original combined records | 50,000 |
| Duplicate records removed | 104 |
| Final cleaned records | 49,896 |
| Total columns | 36 |
| Unique customer IDs | 44,471 |

The dataset was created by combining the supplied CSV and JSON datasets horizontally using their matching row indexes.

**Data limitation:** Independent row-level identifier verification was not available, so correct alignment between the two sources is an assumption.

## 3. Univariate Analysis

Univariate analysis was performed to understand individual variable distributions.

The analysis covered:

- Application status.
- Contract type.
- Client type.
- Portfolio type.
- Distribution channel.
- Yield group.
- Payment type.
- Financial variables such as application amount, credit amount and annuity.

### 3.1 Application Status

| Application Status | Applications |
|---|---:|
| Approved | 31,885 |
| Refused | 8,650 |
| Canceled | 8,503 |
| Unused offer | 858 |
| **Total** | **49,896** |

Approved applications represent approximately 63.90% of the dataset.

### 3.2 Contract Type

| Contract Type | Applications |
|---|---:|
| Consumer loans | 23,507 |
| Cash loans | 20,770 |
| Revolving loans | 5,611 |
| XNA | 8 |

Consumer loans represent the largest application category.

## 4. Outlier Analysis

The Interquartile Range (IQR) method was used to identify potential outliers in numerical financial variables.

| Variable | Outlier Count | Percentage |
|---|---:|---:|
| AMT_APPLICATION | 5,791 | 11.61% |
| AMT_CREDIT | 5,640 | 11.30% |
| AMT_ANNUITY | 2,638 | 5.29% |
| AMT_DOWN_PAYMENT | 2,019 | 4.05% |
| AMT_GOODS_PRICE | 4,188 | 8.39% |

These observations were identified as potential outliers, not automatically treated as incorrect records.

Financial variables can naturally contain extreme values. Therefore, the observations were retained for analysis rather than removed solely because of the IQR results.

## 5. Bivariate Analysis

Bivariate analysis was performed to understand relationships between application outcomes and categorical or numerical variables.

### 5.1 Approval Rate by Contract Type

| Contract Type | Approval Rate |
|---|---:|
| Consumer loans | 85.71% |
| Revolving loans | 50.56% |
| Cash loans | 42.85% |
| XNA | 0% |

Consumer loans recorded the highest observed approval rate among the listed contract types.

### 5.2 Approval Rate by Client Type

| Client Type | Approval Rate |
|---|---:|
| New | 93.70% |
| Refreshed | 73.68% |
| Repeater | 54.93% |
| XNA | 29.82% |

New clients had the highest observed approval rate, while repeater clients accounted for the largest customer group.

### 5.3 Approval Rate by Portfolio

| Portfolio | Approval Rate |
|---|---:|
| POS | 90.46% |
| Cars | 71.43% |
| Cash | 68.91% |
| Cards | 67.40% |
| XNA | 0% |

The Cars category contains only 14 applications, so its approval rate should be interpreted cautiously.

### 5.4 Approval Rate by Channel

| Channel | Approval Rate |
|---|---:|
| Stone | 89.59% |
| Regional / Local | 88.83% |
| Country-wide | 80.97% |
| Contact center | 77.63% |
| Car dealer | 76.47% |
| AP+ | 55.07% |
| Channel of corporate sales | 40.58% |
| Credit and cash offices | 38.99% |

Stone and Regional / Local recorded the highest observed approval rates.

The Car dealer category has only 17 applications, so its result should not be generalised without additional data.

### 5.5 Approval Rate by Yield Group

| Yield Group | Approval Rate |
|---|---:|
| High | 85.02% |
| Middle | 84.64% |
| Low Normal | 78.68% |
| Low Action | 78.12% |
| XNA | 19.29% |

The High and Middle groups recorded relatively higher approval rates than the other listed groups.

### 5.6 Approval Rate by Payment Type

| Payment Type | Approval Rate |
|---|---:|
| Non-cash from your account | 87.76% |
| Cash through the bank | 78.84% |
| Cashless from employer | 65.71% |
| XNA | 36.10% |

The Cashless from employer category contains only 35 applications. The Non-cash from your account category contains 286 applications. Both should be interpreted with their sample sizes in mind.

### 5.7 Application Amount by Status

| Application Status | Average Application Amount | Median |
|---|---:|---:|
| Approved | 174,909.86 | 90,000 |
| Canceled | 6,440.96 | 0 |
| Refused | 318,158.22 | 154,809 |
| Unused offer | 68,814.35 | 57,533.40 |

Refused applications recorded a higher average and median application amount than approved applications.

Canceled applications had a very low average and median application amount.

These differences describe application records and do not establish why applications were refused.

## 6. Multivariate Analysis

Multivariate analysis was performed to examine relationships among multiple numerical variables.

### 6.1 Correlation Analysis

| Variable Relationship | Correlation |
|---|---:|
| Application Amount and Credit Amount | 0.975752 |
| Credit Amount and Annuity | 0.819827 |
| Application Amount and Goods Price | 0.999903 |

**Key observations:**

- Application amount and credit amount show a very strong positive correlation.
- Credit amount and annuity show a strong positive correlation.
- Application amount and goods price show an almost perfect positive correlation.

Correlation indicates association between numerical variables. It does not establish causation.

## 7. Key Business Insights

1. Consumer loans have a substantially higher observed approval rate than cash and revolving loans.
2. New clients have a higher approval rate than refreshed and repeater clients.
3. POS portfolio applications show a high approval rate.
4. Approval rates differ considerably across distribution channels.
5. High and Middle yield groups show relatively higher approval rates.
6. Refused applications have a higher average application amount than approved applications.
7. Application amount and goods price have an extremely strong positive correlation.
8. Financial variables contain potential outliers that should be considered in further analysis.

These insights describe patterns in the available application data. They should not be interpreted as direct measures of customer repayment ability.

## 8. Business Recommendations

Based on the observed application patterns:

- Review the characteristics of cash and revolving loan applications to understand their comparatively lower approval rates.
- Investigate differences in application outcomes across client types.
- Examine channel-level performance while considering the number of applications in each channel.
- Review high-value refused applications to understand the characteristics associated with refusal.
- Consider potential outliers carefully before using financial variables in future predictive modelling.
- Conduct further analysis with verified repayment and default information before making repayment-risk predictions.
- Obtain suitable demographic and customer financial information before attempting age-wise, income-wise or employment-wise risk analysis.

These recommendations are based on observed associations and should not be treated as proof of causal relationships.

## 9. Data Availability and Analysis Limitations

### 9.1 Demographic and Employment Information

The supplied combined dataset contains 36 columns but does not provide the required fields for the requested:

- Age analysis.
- Income analysis.
- Education analysis.
- Occupation analysis.
- Employment analysis.

These analyses could not be performed using the available dataset.

### 9.2 Repayment and Default Information

The available `NAME_CONTRACT_STATUS` column represents historical application decisions, such as Approved and Refused.

It does not indicate whether a customer subsequently repaid a loan or experienced repayment difficulty.

Therefore:

- Actual repayment difficulty percentage cannot be calculated.
- Verified default rates cannot be calculated.
- Actual high-risk customer segments cannot be identified.
- Application refusal patterns must not be treated as repayment defaults.

### 9.3 Other Limitations

1. The CSV and JSON datasets were combined using row indexes; independent row-level alignment verification was unavailable.
2. Some categorical variables contain XNA or other special values.
3. Some categories have very small sample sizes.
4. Missing values remain in selected columns where filling them would not be appropriate.
5. IQR outlier detection identifies potential extreme values but does not establish that those records are incorrect.
6. Correlation does not imply causation.
7. The analysis describes the supplied dataset and should not automatically be generalised to all loan applicants.

## 10. Conclusion

The EDA provided an understanding of historical loan application patterns and differences in application outcomes across contract types, client types, portfolios, channels, yield groups and payment methods.

The analysis also identified potential outliers and strong correlations among financial variables.

These findings provide a foundation for SQL-based analysis and the interactive Streamlit dashboard developed as part of this Credit Risk Analysis project.

However, actual repayment behaviour, customer demographic patterns and loan default risk cannot be evaluated using the supplied application dataset alone. Further analysis would require verified repayment outcomes and suitable customer-level information.

## Additional Analysis: Application Segment Refusal Patterns

To further understand application decisions, refusal rates were calculated across five available categorical variables: client type, contract type, portfolio, channel type and yield group.

The decision-based refusal rate was calculated using only approved and refused applications. Canceled and unused-offer applications were excluded from the denominator.

### Key Findings

1. **Client Type:** Repeater applications had a 28.12% refusal rate, compared with 13.35% for refreshed clients and 4.35% for new clients.

2. **Contract Type:** Cash loans had a 34.72% refusal rate, while revolving loans had 33.82%. Consumer loans had a lower refusal rate of 10.90%.

3. **Portfolio:** Cards and cash portfolios recorded refusal rates of 32.40% and 30.75%, respectively. POS recorded 9.39%. The XNA category was excluded from meaningful portfolio comparisons because it represents an unknown category.

4. **Channel Type:** Corporate sales recorded the highest refusal rate at 58.52% among the listed channels, based on 270 decided applications. AP+ recorded 41.53%, while Stone recorded 10.05%. Smaller groups should be interpreted cautiously.

5. **Yield Group:** Low-action and low-normal groups recorded refusal rates of 21.53% and 20.87%. Middle and high groups recorded 15.16% and 14.93%, respectively. XNA was treated as an unknown category.

### Interpretation

The results indicate that application decisions vary across client, contract, portfolio, channel and yield categories. These differences provide useful descriptive insights for understanding the application approval process.

However, these relationships do not establish causation and should not be interpreted as verified customer default or repayment risk.

### Data Limitations

- The dataset does not contain age, income, education or occupation attributes. Demographic analysis and related dashboard filters are therefore unavailable.
- No verified loan repayment or default outcome is provided.
- Application status represents the application decision, not the customer's eventual repayment behaviour.
- Unknown categories such as XNA should not be treated as meaningful risk segments.
- Small sample groups may produce unstable percentages.

**Conclusion:** This additional analysis strengthens the application-decision analysis while keeping the project's conclusions within the limits of the available dataset. The project is an application analytics solution, not a validated credit-default prediction model.