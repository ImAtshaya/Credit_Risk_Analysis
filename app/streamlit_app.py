
import streamlit as st
import pandas as pd
import plotly.express as px

from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from sqlalchemy.exc import SQLAlchemyError


# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Credit Risk Analysis Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("Credit Risk Analysis Dashboard")
st.caption(
    "Interactive analysis of loan applications using "
    "Python, Streamlit, MySQL and Plotly."
)

st.divider()


# ==================================================
# 2. MYSQL CONNECTION
# ==================================================

@st.cache_resource
def get_engine():
    config = st.secrets["mysql"]

    connection_url = URL.create(
        "mysql+mysqlconnector",
        username=config["user"],
        password=config["password"],
        host=config["host"],
        database=config["database"]
    )

    return create_engine(
        connection_url,
        pool_pre_ping=True
    )


try:
    engine = get_engine()

    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))

    st.sidebar.success("MySQL Connected")

except Exception as error:
    st.error(f"MySQL connection failed: {error}")
    st.stop()


# ==================================================
# 3. LOAD DATA AND CHECK AVAILABLE COLUMNS
# ==================================================

@st.cache_data(ttl=300)
def load_data():
    return pd.read_sql(
        "SELECT * FROM loan_applications",
        engine
    )


try:
    df = load_data()

except Exception as error:
    st.error(f"Unable to retrieve data: {error}")
    st.stop()


if df.empty:
    st.warning("No loan application records found.")
    st.stop()


available_columns = set(df.columns)


# ==================================================
# 4. SIDEBAR FILTERS
# ==================================================

st.sidebar.title("Dashboard Filters")

def get_options(column):
    if column not in available_columns:
        return ["All"]

    values = (
        df[column]
        .dropna()
        .astype(str)
        .sort_values()
        .unique()
        .tolist()
    )

    return ["All"] + values


loan_type = st.sidebar.selectbox(
    "Loan Type",
    get_options("NAME_CONTRACT_TYPE")
)

client_type = st.sidebar.selectbox(
    "Client Type",
    get_options("NAME_CLIENT_TYPE")
)

application_status = st.sidebar.selectbox(
    "Application Status",
    get_options("NAME_CONTRACT_STATUS")
)


# Optional demographic filters.
# They appear only if the columns exist.

optional_filters = {
    "Age Group": ["AGE_GROUP", "age_group"],
    "Income": ["AMT_INCOME_TOTAL", "INCOME"],
    "Education": ["NAME_EDUCATION_TYPE", "EDUCATION"],
    "Occupation": ["OCCUPATION_TYPE", "OCCUPATION"]
}

selected_optional_filters = {}

for label, possible_columns in optional_filters.items():

    matching_column = next(
        (
            column for column in possible_columns
            if column in available_columns
        ),
        None
    )

    if matching_column:

        options = get_options(matching_column)

        selected_optional_filters[matching_column] = (
            st.sidebar.selectbox(label, options)
        )


# ==================================================
# 5. FILTER DATA
# ==================================================

filtered_df = df.copy()


def apply_filter(data, column, selected_value):

    if (
        column in data.columns
        and selected_value != "All"
    ):
        return data[
            data[column].astype(str) == selected_value
        ]

    return data


filtered_df = apply_filter(
    filtered_df,
    "NAME_CONTRACT_TYPE",
    loan_type
)

filtered_df = apply_filter(
    filtered_df,
    "NAME_CLIENT_TYPE",
    client_type
)

filtered_df = apply_filter(
    filtered_df,
    "NAME_CONTRACT_STATUS",
    application_status
)

for column, selected_value in selected_optional_filters.items():

    filtered_df = apply_filter(
        filtered_df,
        column,
        selected_value
    )


# ==================================================
# 6. OVERALL LOAN PORTFOLIO KPIs
# ==================================================

st.header("1. Loan Portfolio Overview")

st.caption("KPIs reflect the selected dashboard filters.")

total_applications = len(filtered_df)

approved = 0
refused = 0

if "NAME_CONTRACT_STATUS" in filtered_df.columns:

    approved = int(
        (
            filtered_df["NAME_CONTRACT_STATUS"]
            == "Approved"
        ).sum()
    )

    refused = int(
        (
            filtered_df["NAME_CONTRACT_STATUS"]
            == "Refused"
        ).sum()
    )


approval_rate = (
    approved / total_applications * 100
    if total_applications else 0
)


if "AMT_CREDIT" in filtered_df.columns:
    total_credit = filtered_df["AMT_CREDIT"].sum()
else:
    total_credit = 0


col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Applications",
    f"{total_applications:,}"
)

col2.metric(
    "Approved Applications",
    f"{approved:,}"
)

col3.metric(
    "Refused Applications",
    f"{refused:,}"
)

col4.metric(
    "Approval Rate",
    f"{approval_rate:.2f}%"
)


col5, col6 = st.columns(2)

col5.metric(
    "Total Credit Amount",
    f"{total_credit:,.2f}"
)

if "AMT_APPLICATION" in filtered_df.columns:

    average_application = (
        filtered_df["AMT_APPLICATION"].mean()
    )

else:
    average_application = 0

col6.metric(
    "Average Application Amount",
    f"{average_application:,.2f}"
)


# ==================================================
# 7. APPLICATION STATUS ANALYSIS
# ==================================================

st.divider()
st.header("2. Application Status Analysis")

if "NAME_CONTRACT_STATUS" in filtered_df.columns:

    status_df = (
        filtered_df["NAME_CONTRACT_STATUS"]
        .value_counts()
        .rename_axis("Application Status")
        .reset_index(name="Applications")
    )

    if not status_df.empty:

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("Application Status Count")

            fig = px.bar(
                status_df,
                x="Application Status",
                y="Applications",
                text="Applications",
                title="Applications by Status"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with col2:

            st.subheader("Application Status Distribution")

            fig = px.pie(
                status_df,
                names="Application Status",
                values="Applications",
                hole=0.45
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        st.dataframe(
            status_df,
            use_container_width=True,
            hide_index=True
        )

else:
    st.info("Application status column is unavailable.")


# ==================================================
# 8. LOAN TYPE DISTRIBUTION
# ==================================================

st.divider()
st.header("3. Loan Type Distribution")

if "NAME_CONTRACT_TYPE" in filtered_df.columns:

    loan_df = (
        filtered_df["NAME_CONTRACT_TYPE"]
        .value_counts()
        .rename_axis("Loan Type")
        .reset_index(name="Applications")
    )

    col1, col2 = st.columns(2)

    with col1:

        fig = px.pie(
            loan_df,
            names="Loan Type",
            values="Applications",
            title="Loan Type Distribution"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        fig = px.bar(
            loan_df,
            x="Loan Type",
            y="Applications",
            text="Applications",
            title="Applications by Loan Type"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

else:
    st.info("Loan type information is unavailable.")


# ==================================================
# 9. CLIENT TYPE ANALYSIS
# ==================================================

st.divider()
st.header("4. Client Type Analysis")

if "NAME_CLIENT_TYPE" in filtered_df.columns:

    client_df = (
        filtered_df["NAME_CLIENT_TYPE"]
        .value_counts()
        .rename_axis("Client Type")
        .reset_index(name="Applications")
    )

    fig = px.bar(
        client_df,
        x="Client Type",
        y="Applications",
        text="Applications",
        title="Applications by Client Type"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.dataframe(
        client_df,
        use_container_width=True,
        hide_index=True
    )


# ==================================================
# 10. APPROVAL ANALYSIS BY LOAN TYPE
# ==================================================

st.divider()
st.header("5. Approval Analysis by Loan Type")

required_columns = [
    "NAME_CONTRACT_TYPE",
    "NAME_CONTRACT_STATUS"
]

if all(
    column in filtered_df.columns
    for column in required_columns
):

    approval_loan_df = (
        filtered_df
        .groupby("NAME_CONTRACT_TYPE")
        .agg(
            total_applications=(
                "NAME_CONTRACT_STATUS",
                "count"
            ),
            approved_applications=(
                "NAME_CONTRACT_STATUS",
                lambda x: (x == "Approved").sum()
            )
        )
        .reset_index()
    )

    approval_loan_df["approval_rate"] = (
        approval_loan_df["approved_applications"]
        / approval_loan_df["total_applications"]
        * 100
    ).round(2)

    fig = px.bar(
        approval_loan_df,
        x="NAME_CONTRACT_TYPE",
        y="approval_rate",
        text="approval_rate",
        title="Approval Rate by Loan Type"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.dataframe(
        approval_loan_df,
        use_container_width=True,
        hide_index=True
    )


# ==================================================
# 11. APPROVAL ANALYSIS BY CLIENT TYPE
# ==================================================

st.divider()
st.header("6. Approval Analysis by Client Type")

if (
    "NAME_CLIENT_TYPE" in filtered_df.columns
    and "NAME_CONTRACT_STATUS" in filtered_df.columns
):

    approval_client_df = (
        filtered_df
        .groupby("NAME_CLIENT_TYPE")
        .agg(
            total_applications=(
                "NAME_CONTRACT_STATUS",
                "count"
            ),
            approved_applications=(
                "NAME_CONTRACT_STATUS",
                lambda x: (x == "Approved").sum()
            )
        )
        .reset_index()
    )

    approval_client_df["approval_rate"] = (
        approval_client_df["approved_applications"]
        / approval_client_df["total_applications"]
        * 100
    ).round(2)

    fig = px.bar(
        approval_client_df,
        x="NAME_CLIENT_TYPE",
        y="approval_rate",
        text="approval_rate",
        title="Approval Rate by Client Type"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.dataframe(
        approval_client_df,
        use_container_width=True,
        hide_index=True
    )


# ==================================================
# 12. APPLICATION AMOUNT ANALYSIS
# ==================================================

st.divider()
st.header("7. Application Amount Analysis")

if (
    "NAME_CONTRACT_TYPE" in filtered_df.columns
    and "AMT_APPLICATION" in filtered_df.columns
):

    application_amount_df = (
        filtered_df
        .groupby("NAME_CONTRACT_TYPE")["AMT_APPLICATION"]
        .mean()
        .reset_index()
    )

    application_amount_df.rename(
        columns={
            "AMT_APPLICATION": "Average Application Amount"
        },
        inplace=True
    )

    fig = px.bar(
        application_amount_df,
        x="NAME_CONTRACT_TYPE",
        y="Average Application Amount",
        title="Average Application Amount by Loan Type"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.dataframe(
        application_amount_df,
        use_container_width=True,
        hide_index=True
    )


# ==================================================
# 13. CREDIT AMOUNT ANALYSIS
# ==================================================

st.divider()
st.header("8. Credit Amount Analysis")

if (
    "NAME_CONTRACT_TYPE" in filtered_df.columns
    and "AMT_CREDIT" in filtered_df.columns
):

    credit_df = (
        filtered_df
        .groupby("NAME_CONTRACT_TYPE")["AMT_CREDIT"]
        .mean()
        .reset_index()
    )

    credit_df.rename(
        columns={
            "AMT_CREDIT": "Average Credit Amount"
        },
        inplace=True
    )

    fig = px.bar(
        credit_df,
        x="NAME_CONTRACT_TYPE",
        y="Average Credit Amount",
        title="Average Credit Amount by Loan Type"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.dataframe(
        credit_df,
        use_container_width=True,
        hide_index=True
    )


# ==================================================
# 14. PREVIOUS APPLICATION OUTCOMES
# ==================================================

st.divider()
st.header("9. Previous Application Outcomes")

st.caption(
    "Application outcomes available in the current loan application dataset."
)

if "NAME_CONTRACT_STATUS" in filtered_df.columns:

    previous_outcomes = (
        filtered_df["NAME_CONTRACT_STATUS"]
        .value_counts()
        .rename_axis("Application Outcome")
        .reset_index(name="Applications")
    )

    fig = px.pie(
        previous_outcomes,
        names="Application Outcome",
        values="Applications",
        title="Application Outcome Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.dataframe(
        previous_outcomes,
        use_container_width=True,
        hide_index=True
    )


# ==================================================
# 15. FINANCIAL AND CREDIT RISK INDICATORS
# ==================================================

st.divider()
st.header("10. Financial and Credit Risk Indicators")

financial_columns = [
    "AMT_APPLICATION",
    "AMT_CREDIT",
    "AMT_ANNUITY",
    "AMT_DOWN_PAYMENT",
    "AMT_GOODS_PRICE"
]

existing_financial_columns = [
    column for column in financial_columns
    if column in filtered_df.columns
]

if existing_financial_columns:

    financial_summary = (
        filtered_df[existing_financial_columns]
        .describe()
        .T
        .reset_index()
    )

    financial_summary.rename(
        columns={"index": "Financial Indicator"},
        inplace=True
    )

    st.dataframe(
        financial_summary,
        use_container_width=True,
        hide_index=True
    )

    if "AMT_CREDIT" in filtered_df.columns:

        fig = px.histogram(
            filtered_df,
            x="AMT_CREDIT",
            nbins=40,
            title="Credit Amount Distribution"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# ==================================================
# 16. DEMOGRAPHIC AND EMPLOYMENT ANALYSIS
# ==================================================

st.divider()
st.header("11. Customer Demographic and Employment Analysis")

demographic_fields = {
    "Age": ["AGE", "DAYS_BIRTH"],
    "Income": ["AMT_INCOME_TOTAL", "INCOME"],
    "Education": ["NAME_EDUCATION_TYPE", "EDUCATION"],
    "Occupation": ["OCCUPATION_TYPE", "OCCUPATION"],
    "Employment": ["DAYS_EMPLOYED", "EMPLOYMENT"]
}

for label, possible_columns in demographic_fields.items():

    matching_column = next(
        (
            column for column in possible_columns
            if column in available_columns
        ),
        None
    )

    if matching_column:

        st.subheader(f"{label} Analysis")

        if pd.api.types.is_numeric_dtype(df[matching_column]):

            st.write(
                filtered_df[matching_column].describe()
            )

            fig = px.histogram(
                filtered_df,
                x=matching_column,
                title=f"{label} Distribution"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:

            category_df = (
                filtered_df[matching_column]
                .value_counts()
                .reset_index()
            )

            category_df.columns = [
                label,
                "Applications"
            ]

            fig = px.bar(
                category_df,
                x=label,
                y="Applications",
                title=f"{label} Distribution"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    else:

        st.info(
            f"{label} analysis unavailable: "
            "the required column is not present in the current dataset."
        )


# ==================================================
# 17. REPAYMENT DIFFICULTY AND HIGH-RISK ANALYSIS
# ==================================================

st.divider()
st.header("12. Repayment Difficulty and High-Risk Analysis")

repayment_candidates = [
    "TARGET",
    "DEFAULT",
    "REPAYMENT_DIFFICULTY",
    "LOAN_DEFAULT"
]

repayment_column = next(
    (
        column for column in repayment_candidates
        if column in available_columns
    ),
    None
)

if repayment_column:

    st.write(
        f"Available repayment indicator: {repayment_column}"
    )

    st.info(
        "Validate the meaning and coding of this field "
        "before interpreting it as repayment difficulty."
    )

else:

    st.warning(
        "A verified repayment difficulty/default indicator "
        "is not available in the current dataset. "
        "Repayment difficulty percentage cannot be calculated."
    )


st.subheader("Application Refusal Patterns")

if "NAME_CONTRACT_STATUS" in filtered_df.columns:

    refusal_df = filtered_df[
        filtered_df["NAME_CONTRACT_STATUS"] == "Refused"
    ]

    st.metric(
        "Refused Applications",
        f"{len(refusal_df):,}"
    )

    st.caption(
        "Refusal patterns describe application outcomes. "
        "They must not be interpreted as actual repayment defaults."
    )

    if (
        not refusal_df.empty
        and "NAME_CONTRACT_TYPE" in refusal_df.columns
    ):

        refusal_segments = (
            refusal_df["NAME_CONTRACT_TYPE"]
            .value_counts()
            .reset_index()
        )

        refusal_segments.columns = [
            "Loan Type",
            "Refused Applications"
        ]

        fig = px.bar(
            refusal_segments,
            x="Loan Type",
            y="Refused Applications",
            title="Refused Applications by Loan Type"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# ==================================================
# 18. SQL QUERY EXPLORER - 20 GUVI QUERIES
# ==================================================

st.divider()
st.header("13. SQL Query Explorer")

st.caption(
    "Execute the 20 predefined SQL analytical queries "
    "directly from the MySQL database."
)


sql_queries = {

    "1. Retrieve all loan applications": """
        SELECT *
        FROM loan_applications
        LIMIT 1000
    """,

    "2. Contract type and contract status": """
        SELECT
            SK_ID_CURR,
            NAME_CONTRACT_TYPE,
            NAME_CONTRACT_STATUS
        FROM loan_applications
    """,

    "3. Approved applications": """
        SELECT *
        FROM loan_applications
        WHERE NAME_CONTRACT_STATUS = 'Approved'
        LIMIT 1000
    """,

    "4. Refused applications": """
        SELECT *
        FROM loan_applications
        WHERE NAME_CONTRACT_STATUS = 'Refused'
        LIMIT 1000
    """,

    "5. Repeater client applications": """
        SELECT *
        FROM loan_applications
        WHERE NAME_CLIENT_TYPE = 'Repeater'
        LIMIT 1000
    """,

    "6. Total loan applications": """
        SELECT COUNT(*) AS total_loan_applications
        FROM loan_applications
    """,

    "7. Total credit amount": """
        SELECT ROUND(SUM(AMT_CREDIT), 2)
        AS total_credit_amount
        FROM loan_applications
    """,

    "8. Average loan application amount": """
        SELECT ROUND(AVG(AMT_APPLICATION), 2)
        AS average_application_amount
        FROM loan_applications
    """,

    "9. Applications by contract status": """
        SELECT
            NAME_CONTRACT_STATUS,
            COUNT(*) AS total_applications
        FROM loan_applications
        GROUP BY NAME_CONTRACT_STATUS
        ORDER BY total_applications DESC
    """,

    "10. Average annuity by contract type": """
        SELECT
            NAME_CONTRACT_TYPE,
            ROUND(AVG(AMT_ANNUITY), 2)
            AS average_annuity_amount
        FROM loan_applications
        GROUP BY NAME_CONTRACT_TYPE
        ORDER BY average_annuity_amount DESC
    """,

    "11. Credit amount above 500000": """
        SELECT
            SK_ID_CURR,
            NAME_CONTRACT_TYPE,
            NAME_CONTRACT_STATUS,
            AMT_CREDIT
        FROM loan_applications
        WHERE AMT_CREDIT > 500000
        ORDER BY AMT_CREDIT DESC
        LIMIT 1000
    """,

    "12. Down payment above 50000": """
        SELECT
            SK_ID_CURR,
            NAME_CONTRACT_TYPE,
            AMT_DOWN_PAYMENT
        FROM loan_applications
        WHERE AMT_DOWN_PAYMENT > 50000
        ORDER BY AMT_DOWN_PAYMENT DESC
    """,

    "13. Applications by client type": """
        SELECT
            NAME_CLIENT_TYPE,
            COUNT(*) AS total_applications
        FROM loan_applications
        GROUP BY NAME_CLIENT_TYPE
        ORDER BY total_applications DESC
    """,

    "14. Average credit by contract status": """
        SELECT
            NAME_CONTRACT_STATUS,
            ROUND(AVG(AMT_CREDIT), 2)
            AS average_credit_amount
        FROM loan_applications
        GROUP BY NAME_CONTRACT_STATUS
        ORDER BY average_credit_amount DESC
    """,

    "15. Top 5 product combinations": """
        SELECT
            PRODUCT_COMBINATION,
            COUNT(*) AS total_applications
        FROM loan_applications
        GROUP BY PRODUCT_COMBINATION
        ORDER BY total_applications DESC
        LIMIT 5
    """,

    "16. Total credit for approved and refused applications": """
        SELECT
            NAME_CONTRACT_STATUS,
            ROUND(SUM(AMT_CREDIT), 2)
            AS total_credit_amount
        FROM loan_applications
        WHERE NAME_CONTRACT_STATUS
            IN ('Approved', 'Refused')
        GROUP BY NAME_CONTRACT_STATUS
        ORDER BY NAME_CONTRACT_STATUS
    """,

    "17. Top 3 contract types by average credit": """
        SELECT
            NAME_CONTRACT_TYPE,
            ROUND(AVG(AMT_CREDIT), 2)
            AS average_credit_amount
        FROM loan_applications
        GROUP BY NAME_CONTRACT_TYPE
        ORDER BY average_credit_amount DESC
        LIMIT 3
    """,

    "18. Total application amount by payment type": """
        SELECT
            NAME_PAYMENT_TYPE,
            ROUND(SUM(AMT_APPLICATION), 2)
            AS total_application_amount
        FROM loan_applications
        GROUP BY NAME_PAYMENT_TYPE
        ORDER BY total_application_amount DESC
    """,

    "19. Top 5 seller industries by total credit": """
        SELECT
            NAME_SELLER_INDUSTRY,
            ROUND(SUM(AMT_CREDIT), 2)
            AS total_credit_amount
        FROM loan_applications
        GROUP BY NAME_SELLER_INDUSTRY
        ORDER BY total_credit_amount DESC
        LIMIT 5
    """,

    "20. Approval percentage by contract type": """
        SELECT
            NAME_CONTRACT_TYPE,
            COUNT(*) AS total_applications,
            SUM(
                CASE
                    WHEN NAME_CONTRACT_STATUS = 'Approved'
                    THEN 1 ELSE 0
                END
            ) AS approved_applications,
            ROUND(
                SUM(
                    CASE
                        WHEN NAME_CONTRACT_STATUS = 'Approved'
                        THEN 1 ELSE 0
                    END
                ) * 100.0 / COUNT(*),
                2
            ) AS approval_percentage
        FROM loan_applications
        GROUP BY NAME_CONTRACT_TYPE
        ORDER BY approval_percentage DESC
    """
}


selected_query = st.selectbox(
    "Select a predefined SQL query",
    list(sql_queries.keys())
)


with st.expander("View SQL Query"):

    st.code(
        sql_queries[selected_query],
        language="sql"
    )


if st.button(
    "Run SQL Query",
    type="primary"
):

    try:

        with st.spinner("Executing SQL query..."):

            result_df = pd.read_sql(
                text(sql_queries[selected_query]),
                engine
            )

        st.success("SQL query executed successfully!")

        st.metric(
            "Rows Returned",
            f"{len(result_df):,}"
        )

        st.dataframe(
            result_df,
            use_container_width=True,
            hide_index=True
        )

        csv_data = result_df.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            "Download Query Results as CSV",
            data=csv_data,
            file_name="sql_query_results.csv",
            mime="text/csv"
        )

    except SQLAlchemyError as error:

        st.error(f"SQL execution error: {error}")

    except Exception as error:

        st.error(f"Unexpected error: {error}")


# ==================================================
# 19. FINAL DASHBOARD MESSAGE
# ==================================================

st.divider()

st.success(
    "Dashboard data retrieved successfully from MySQL!"
)

st.caption(
    f"Total records in database: {len(df):,} | "
    f"Records after filters: {len(filtered_df):,}"
)
