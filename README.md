# Credit Risk Analysis – Loan Application Analytics

## Project Overview

This project analyses historical loan application data to identify patterns in application outcomes, customer categories, loan types and financial variables.

The project uses Python for data cleaning and Exploratory Data Analysis (EDA), MySQL for database storage and SQL analysis, and Streamlit for an interactive dashboard.

**Important:** This project analyses historical loan application decisions. It does not measure actual loan repayment behaviour or predict loan defaults because a verified repayment/default target is not available in the supplied dataset.

## Project Objectives

- Understand and clean the supplied loan application datasets.
- Perform exploratory data analysis and identify important patterns.
- Analyse loan application outcomes using SQL.
- Connect Python with a MySQL database.
- Develop an interactive dashboard using Streamlit.
- Present findings and business recommendations.
- Communicate data limitations accurately.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data analysis and integration |
| Pandas | Data manipulation and cleaning |
| NumPy | Numerical operations |
| Matplotlib | Data visualisation |
| Seaborn | Statistical visualisation |
| MySQL | Database management |
| SQLAlchemy | Database connection |
| mysql-connector-python | MySQL connectivity |
| Streamlit | Interactive dashboard |
| Plotly | Interactive charts |
| Jupyter Notebook | Data analysis |
| VS Code | Application development |

## Project Structure

```text
Credit_Risk_Analysis/
│
├── data/
│   ├── raw/
│   │   ├── Loan_data_1st_half.csv
│   │   └── Loan_data_2nd_half.json
│   │
│   └── processed/
│       └── loan_data_cleaned.csv
│
├── notebooks/
│   ├── 01_data_understanding_and_cleaning.ipynb
│   ├── 02_eda.ipynb
│   └── 03_mysql_integration.ipynb
│
├── sql/
│   ├── 01_create_database_and_table.sql
│   └── 02_credit_risk_analysis_queries.sql
│
├── reports/
│   ├── EDA_Insights.md
│   ├── SQL_Analysis_Findings.md
│   ├── Credit_Risk_Analysis_Final_Report.pdf
│   └── Project_Screenshots/
│
├── app/
│   └── streamlit_app.py
│
├── .gitignore
└── README.md
```

**Note:** The local MySQL credentials file (`app/.streamlit/secrets.toml`) and virtual environment (`app/.venv/`) are created locally and excluded from GitHub.

## Dataset Information

The project uses two datasets supplied for the assignment:

- CSV dataset containing 50,000 records and 18 columns.
- JSON dataset containing 50,000 records and 18 columns.

The datasets were combined horizontally using their matching row indexes.

### Final cleaned dataset

| Description | Value |
|---|---:|
| Combined records | 50,000 |
| Duplicate records removed | 104 |
| Final records | 49,896 |
| Columns | 36 |
| Unique customer IDs | 44,471 |

The cleaned dataset is stored at:

`data/processed/loan_data_cleaned.csv`

**Data alignment limitation:** The CSV and JSON sources were combined using matching row indexes. Independent row-level identifier verification was not available, so correct alignment is an assumption.

## Data Cleaning

The following cleaning operations were performed:

- Removed 104 exact duplicate rows.
- Replaced the special value `365243` with missing values in five DAYS columns.
- Replaced `SELLERPLACE_AREA = -1` with a missing value.
- Filled missing `NAME_TYPE_SUITE` values with `Not provided`.
- Filled missing `PRODUCT_COMBINATION` values with `Not recorded`.
- Retained other missing values where automatic imputation was not justified.
- Preserved categorical codes such as XNA and XAP for analysis.

## Exploratory Data Analysis

EDA covered:

- Univariate analysis.
- Categorical and numerical distributions.
- Potential outlier identification using the IQR method.
- Bivariate analysis.
- Multivariate analysis.
- Correlation analysis.
- Application outcome comparisons.

### Selected findings

- Total applications: 49,896.
- Approved applications: 31,885.
- Refused applications: 8,650.
- Overall approval rate: 63.90%.
- Consumer loan approval rate: 85.71%.
- New client approval rate: 93.70%.
- POS portfolio approval rate: 90.46%.

These are descriptive findings from the supplied application records.

See `reports/EDA_Insights.md` for detailed findings.

## MySQL and SQL Analysis

The cleaned dataset was imported into MySQL.

**Database:** `credit_risk_analysis`

**Table:** `loan_applications`

A total of 20 SQL analytical queries were written and executed.

The queries cover:

- Application records and status.
- Contract types.
- Approved and refused applications.
- Client types.
- Application and credit amounts.
- Annuity and down-payment analysis.
- Product combinations.
- Payment types.
- Seller industries.
- Approval percentages and category comparisons.

The SQL Query Explorer in the Streamlit dashboard was also tested, and all 20 predefined queries executed successfully.

See the following files:

- `sql/01_create_database_and_table.sql`
- `sql/02_credit_risk_analysis_queries.sql`
- `reports/SQL_Analysis_Findings.md`

## Streamlit Dashboard

An interactive dashboard was developed using Streamlit and Plotly, with data retrieved from the MySQL database.

### Dashboard features

**Application overview and KPIs**
- Total applications.
- Approved applications.
- Refused applications.
- Overall approval rate.
- Financial summary indicators.

**Application analysis**
- Application status distribution.
- Loan type distribution.
- Client type distribution.
- Approval rate by loan type.
- Approval rate by client type.
- Application status by loan type.
- Application amount analysis.
- Credit amount analysis.

**Customer demographic and employment analysis**
- Age analysis.
- Income analysis.
- Education analysis.
- Occupation analysis.
- Employment analysis.

The dashboard checks for the required columns. These analyses display availability messages because the corresponding demographic and employment fields are not present in the supplied 36-column dataset.

**Repayment difficulty and high-risk analysis**
- Displays a data-availability warning when a verified repayment/default indicator is missing.
- Shows application refusal patterns by loan type.
- Distinguishes refused applications from actual repayment defaults.

The refusal analysis describes historical application decisions. It must not be interpreted as a measure of repayment failure or actual customer default risk.

**SQL Query Explorer**
- Provides 20 predefined SQL analytical queries.
- Allows users to select and execute queries.
- Displays query results in the dashboard.
- Supports inspection of SQL queries and result tables.
- Provides CSV export for query results.

### Interactive filters

The dashboard includes:

1. Loan Type
2. Client Type
3. Application Status

The results update according to the selected filters.

### Dashboard testing

The following checks were performed:

- MySQL connection verified successfully.
- Dashboard launched successfully.
- Dashboard sections, charts and KPI displays reviewed.
- Sidebar filters tested.
- Demographic and employment data-availability messages displayed.
- Repayment/default data limitation displayed.
- Application refusal analysis displayed.
- All 20 SQL Query Explorer queries executed successfully.

## Running the Dashboard

### Prerequisites

- Python 3.10 or a compatible Python version.
- MySQL Server.
- Visual Studio Code or another Python editor.

### Step 1: Open the project folder

Open the `Credit_Risk_Analysis` project folder in VS Code.

### Step 2: Navigate to the app directory

```powershell
cd app
```

### Step 3: Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4: Install required packages

If setting up the environment for the first time:

```powershell
python -m pip install streamlit pandas plotly sqlalchemy mysql-connector-python
```

### Step 5: Configure MySQL credentials

Create the file:

`app/.streamlit/secrets.toml`

Add your local MySQL configuration:

```toml
[mysql]
host = "localhost"
user = "root"
password = "YOUR_MYSQL_PASSWORD"
database = "credit_risk_analysis"
```

Replace the placeholder with your own local MySQL password.

**Security:** Never upload `secrets.toml` or real database credentials to GitHub.

### Step 6: Start MySQL Server

Ensure your local MySQL server is running and the `credit_risk_analysis` database and `loan_applications` table are available.

### Step 7: Run Streamlit

From the `app` directory, execute:

```powershell
python -m streamlit run streamlit_app.py
```

The dashboard should open in your browser at:

`http://localhost:8501`

## Key Business Insights

- Consumer loans showed a higher observed approval rate than cash and revolving loans.
- New clients showed a higher approval rate than repeater clients.
- Approval rates varied across distribution channels.
- Repeater clients had higher average application and credit amounts.
- Financial variables showed strong positive correlations.
- Refused applications showed different financial and categorical patterns from approved applications.

These observations are descriptive. They do not establish causal relationships or prove actual repayment risk.

## Project Limitations

- The application status field represents historical application decisions, not actual loan repayment or default outcomes.
- The dataset does not contain the required age, income, education, occupation and employment fields for the requested demographic analysis.
- A verified repayment/default indicator is unavailable, so repayment difficulty percentages and actual default-risk segments cannot be calculated.
- CSV and JSON row alignment was assumed based on matching indexes.
- Some categories have small sample sizes.
- XNA and other special category codes require cautious interpretation.
- Potential outliers were retained because extreme financial values are not necessarily erroneous.
- Correlation does not imply causation.
- Findings should not automatically be generalised beyond the supplied dataset.

## Future Improvements

- Obtain verified repayment and default information.
- Integrate suitable customer-level demographic and financial data when reliable matching identifiers are available.
- Explore predictive modelling only when an appropriate and verified target variable is available.
- Improve source-level data validation and record matching.
- Extend dashboard analysis when additional relevant data becomes available.

## Conclusion

This project demonstrates an end-to-end data analytics workflow combining Python, Pandas, NumPy, EDA, MySQL, SQL and Streamlit.

It transforms the supplied loan application data into a cleaned dataset, extracts analytical findings through Python and 20 SQL queries, and presents the results through an interactive MySQL-connected dashboard.

The project provides a foundation for further credit-risk research using verified customer information and repayment outcomes.
