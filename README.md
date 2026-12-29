# Credit Risk Analysis – Loan Application Analytics

## Project Overview

This project analyses historical loan application data to identify patterns in application outcomes, customer categories, loan types and financial variables.

The project uses Python for data cleaning and Exploratory Data Analysis (EDA), MySQL for database storage and SQL analysis, and Streamlit for an interactive dashboard.

**Important:** This project analyses historical loan application decisions. It does not predict actual loan repayment or default because a verified repayment/default target is not available in the supplied dataset.

## Project Objectives

- Understand and clean the supplied loan application datasets.
- Perform exploratory data analysis and identify important patterns.
- Analyse loan application outcomes using SQL.
- Connect Python with a MySQL database.
- Develop an interactive dashboard using Streamlit.
- Present findings and business recommendations.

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
│   ├── streamlit_app.py
│   ├── .streamlit/
│   │   └── secrets.toml
│   └── .venv/
│
└── README.md
```

## Dataset Information

The project uses two supplied datasets:

- CSV dataset containing 50,000 records and 18 columns.
- JSON dataset containing 50,000 records and 18 columns.

The datasets were combined horizontally using their row indexes.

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

**Data alignment limitation:** The CSV and JSON sources were combined using matching row indexes. Independent row-level identifier verification was not available.

## Data Cleaning

The following cleaning operations were performed:

- Removed 104 exact duplicate rows.
- Replaced the special value `365243` with missing values in five DAYS columns.
- Replaced `SELLERPLACE_AREA = -1` with a missing value.
- Filled missing `NAME_TYPE_SUITE` values with `Not provided`.
- Filled missing `PRODUCT_COMBINATION` values with `Not recorded`.
- Retained other missing values where appropriate.
- Preserved categorical codes such as XNA and XAP.

## Exploratory Data Analysis

EDA covered:

- Univariate analysis
- Categorical and numerical distributions
- Potential outlier identification using IQR
- Bivariate analysis
- Multivariate analysis
- Correlation analysis
- Application outcome comparisons

### Selected findings

- Total applications: 49,896.
- Approved applications: 31,885.
- Refused applications: 8,650.
- Overall approval rate: 63.90%.
- Consumer loan approval rate: 85.71%.
- New client approval rate: 93.70%.
- POS portfolio approval rate: 90.46%.

See `reports/EDA_Insights.md` for detailed findings.

## MySQL and SQL Analysis

The cleaned dataset was imported into MySQL.

**Database:** `credit_risk_analysis`

**Table:** `loan_applications`

A total of 20 SQL queries were written and executed to analyse:

- Application status distribution
- Contract types
- Approval and refusal rates
- Client types
- Portfolio categories
- Distribution channels
- Yield groups
- Payment types
- Average financial amounts

See the following files:

- `sql/01_create_database_and_table.sql`
- `sql/02_credit_risk_analysis_queries.sql`
- `reports/SQL_Analysis_Findings.md`

## Streamlit Dashboard

An interactive dashboard was developed using Streamlit and Plotly.

### Dashboard features

- Total application KPI
- Approved application KPI
- Refused application KPI
- Overall approval rate
- Application status charts
- Loan type distribution
- Client type distribution
- Approval rate by loan type
- Approval rate by client type
- Application status by loan type
- Average application amount analysis
- Average credit amount analysis

### Interactive filters

1. Loan Type
2. Client Type
3. Application Status

The dashboard retrieves data from the MySQL database and updates its results based on the selected filters.

## Running the Dashboard

### Prerequisites

- Python 3.10 or compatible Python version
- MySQL Server
- Visual Studio Code or another Python editor

### Step 1: Open the project folder

Open the `Credit_Risk_Analysis` project folder in VS Code.

### Step 2: Activate the virtual environment

In the VS Code terminal, navigate to the app folder:

```powershell
cd app
```

Activate the virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 3: Install required packages

If setting up the environment for the first time:

```powershell
python -m pip install streamlit pandas plotly sqlalchemy mysql-connector-python
```

### Step 4: Configure MySQL credentials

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

**Security:** Never upload `secrets.toml` or real database passwords to GitHub.

### Step 5: Start MySQL Server

Ensure your local MySQL server is running and the `credit_risk_analysis` database and `loan_applications` table are available.

### Step 6: Run Streamlit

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

These observations are descriptive and do not establish causal relationships.

## Project Limitations

- Application outcomes do not represent actual loan repayment or default.
- CSV and JSON row alignment was assumed based on matching indexes.
- Some categories have small sample sizes.
- XNA values require cautious interpretation.
- Potential outliers were retained for analysis.
- Correlation does not imply causation.

## Future Improvements

- Obtain verified repayment and default information.
- Explore predictive modelling when a suitable target variable is available.
- Improve data validation and source-level record matching.
- Add further dashboard analysis and monitoring features.

## Conclusion

This project demonstrates a practical data analytics workflow combining Python, Pandas, EDA, MySQL, SQL and Streamlit.

It transforms raw loan application data into a cleaned dataset, extracts analytical findings and presents them through an interactive dashboard.

The project provides a foundation for further credit-risk research using verified repayment information.