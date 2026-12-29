import streamlit as st
import pandas as pd
import plotly.express as px

from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL


# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Credit Risk Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("Credit Risk Analysis Dashboard")
st.caption(
    "Interactive analysis of loan applications using Python, Streamlit and MySQL."
)
st.divider()


# --------------------------------------------------
# 2. MYSQL CONNECTION
# --------------------------------------------------

engine = None

try:
    mysql_config = st.secrets["mysql"]

    connection_url = URL.create(
        "mysql+mysqlconnector",
        username=mysql_config["user"],
        password=mysql_config["password"],
        host=mysql_config["host"],
        database=mysql_config["database"]
    )

    engine = create_engine(connection_url)


    # --------------------------------------------------
    # 3. SIDEBAR FILTERS
    # --------------------------------------------------

    st.sidebar.title("Dashboard Filters")

    loan_type = st.sidebar.selectbox(
        "Loan Type",
        ["All", "Cash loans", "Consumer loans", "Revolving loans", "XNA"]
    )

    client_type = st.sidebar.selectbox(
        "Client Type",
        ["All", "New", "Refreshed", "Repeater", "XNA"]
    )

    application_status = st.sidebar.selectbox(
        "Application Status",
        ["All", "Approved", "Refused", "Canceled", "Unused offer"]
    )


    # --------------------------------------------------
    # 4. FILTER CONDITIONS
    # --------------------------------------------------

    # Loan type and client type filters
    base_conditions = """
        WHERE (:loan_type = 'All'
               OR NAME_CONTRACT_TYPE = :loan_type)
        AND (:client_type = 'All'
             OR NAME_CLIENT_TYPE = :client_type)
    """

    # All three filters
    all_conditions = base_conditions + """
        AND (:application_status = 'All'
             OR NAME_CONTRACT_STATUS = :application_status)
    """

    filter_params = {
        "loan_type": loan_type,
        "client_type": client_type,
        "application_status": application_status
    }


    # --------------------------------------------------
    # 5. APPLICATION STATUS DATA
    # --------------------------------------------------

    status_query = text("""
        SELECT
            NAME_CONTRACT_STATUS,
            COUNT(*) AS total
        FROM loan_applications
    """ + all_conditions + """
        GROUP BY NAME_CONTRACT_STATUS
    """)

    status_df = pd.read_sql(
        status_query,
        engine,
        params=filter_params
    )


    # --------------------------------------------------
    # 6. LOAN PORTFOLIO OVERVIEW - KPI
    # --------------------------------------------------

    st.header("Loan Portfolio Overview")
    st.caption("KPI values reflect all selected filters.")

    if not status_df.empty:

        status_counts = dict(
            zip(
                status_df["NAME_CONTRACT_STATUS"],
                status_df["total"]
            )
        )

        total_applications = int(status_df["total"].sum())

        approved = int(status_counts.get("Approved", 0))
        refused = int(status_counts.get("Refused", 0))

        approval_rate = (
            approved / total_applications * 100
            if total_applications > 0
            else 0
        )

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Total Applications",
            f"{total_applications:,}"
        )

        col2.metric(
            "Approved",
            f"{approved:,}"
        )

        col3.metric(
            "Refused",
            f"{refused:,}"
        )

        col4.metric(
            "Approval Rate",
            f"{approval_rate:.2f}%"
        )

    else:
        st.info("No applications found for the selected filters.")


    # --------------------------------------------------
    # 7. APPLICATION STATUS ANALYSIS
    # --------------------------------------------------

    st.divider()
    st.header("1. Application Status Analysis")

    if not status_df.empty:

        st.caption(
            "Shows the number and percentage of applications in each status."
        )

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Application Status Count")

            st.bar_chart(
                status_df,
                x="NAME_CONTRACT_STATUS",
                y="total"
            )

        with col2:
            st.subheader("Application Status Distribution")

            status_pie = px.pie(
                status_df,
                names="NAME_CONTRACT_STATUS",
                values="total",
                hole=0.45
            )

            st.plotly_chart(
                status_pie,
                use_container_width=True
            )

        st.dataframe(
            status_df,
            use_container_width=True,
            hide_index=True
        )


    # --------------------------------------------------
    # 8. LOAN TYPE DISTRIBUTION
    # --------------------------------------------------

    st.divider()
    st.header("2. Loan Type Distribution")

    # Ignore the loan type filter so all loan types
    # remain available for comparison.
    loan_distribution_conditions = """
        WHERE (:client_type = 'All'
               OR NAME_CLIENT_TYPE = :client_type)
        AND (:application_status = 'All'
             OR NAME_CONTRACT_STATUS = :application_status)
    """

    loan_distribution_query = text("""
        SELECT
            NAME_CONTRACT_TYPE,
            COUNT(*) AS total_applications
        FROM loan_applications
    """ + loan_distribution_conditions + """
        GROUP BY NAME_CONTRACT_TYPE
    """)

    loan_distribution_df = pd.read_sql(
        loan_distribution_query,
        engine,
        params=filter_params
    )

    if not loan_distribution_df.empty:

        loan_pie = px.pie(
            loan_distribution_df,
            names="NAME_CONTRACT_TYPE",
            values="total_applications"
        )

        st.plotly_chart(
            loan_pie,
            use_container_width=True
        )

        st.dataframe(
            loan_distribution_df,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No loan type data available.")


    # --------------------------------------------------
    # 9. CLIENT TYPE DISTRIBUTION
    # --------------------------------------------------

    st.divider()
    st.header("3. Client Type Distribution")

    # Ignore the client type filter so all client types
    # remain available for comparison.
    client_distribution_conditions = """
        WHERE (:loan_type = 'All'
               OR NAME_CONTRACT_TYPE = :loan_type)
        AND (:application_status = 'All'
             OR NAME_CONTRACT_STATUS = :application_status)
    """

    client_distribution_query = text("""
        SELECT
            NAME_CLIENT_TYPE,
            COUNT(*) AS total_applications
        FROM loan_applications
    """ + client_distribution_conditions + """
        GROUP BY NAME_CLIENT_TYPE
    """)

    client_distribution_df = pd.read_sql(
        client_distribution_query,
        engine,
        params=filter_params
    )

    if not client_distribution_df.empty:

        client_pie = px.pie(
            client_distribution_df,
            names="NAME_CLIENT_TYPE",
            values="total_applications"
        )

        st.plotly_chart(
            client_pie,
            use_container_width=True
        )

        st.dataframe(
            client_distribution_df,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No client type data available.")


    # --------------------------------------------------
    # 10. APPROVAL ANALYSIS BY LOAN TYPE
    # --------------------------------------------------

    st.divider()
    st.header("4. Approval Analysis by Loan Type")

    # IMPORTANT:
    # Ignore Application Status and Loan Type filters.
    # Keep Client Type filter.
    # This allows a valid comparison between loan types.

    approval_loan_conditions = """
        WHERE (:client_type = 'All'
               OR NAME_CLIENT_TYPE = :client_type)
    """

    approval_loan_query = text("""
        SELECT
            NAME_CONTRACT_TYPE,
            COUNT(*) AS total_applications,

            SUM(
                CASE
                    WHEN NAME_CONTRACT_STATUS = 'Approved'
                    THEN 1 ELSE 0
                END
            ) AS approved_applications

        FROM loan_applications
    """ + approval_loan_conditions + """
        GROUP BY NAME_CONTRACT_TYPE
    """)

    approval_loan_df = pd.read_sql(
        approval_loan_query,
        engine,
        params={"client_type": client_type}
    )

    if not approval_loan_df.empty:

        approval_loan_df["approval_rate"] = (
            approval_loan_df["approved_applications"]
            / approval_loan_df["total_applications"]
            * 100
        )

        approval_loan_df["approval_rate"] = (
            approval_loan_df["approval_rate"].round(2)
        )

        st.bar_chart(
            approval_loan_df,
            x="NAME_CONTRACT_TYPE",
            y="approval_rate"
        )

        st.dataframe(
            approval_loan_df,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No approval data available for loan types.")


    # --------------------------------------------------
    # 11. APPROVAL ANALYSIS BY CLIENT TYPE
    # --------------------------------------------------

    st.divider()
    st.header("5. Approval Analysis by Client Type")

    # IMPORTANT:
    # Ignore Application Status and Client Type filters.
    # Keep Loan Type filter.
    # This allows a valid comparison between client types.

    approval_client_conditions = """
        WHERE (:loan_type = 'All'
               OR NAME_CONTRACT_TYPE = :loan_type)
    """

    approval_client_query = text("""
        SELECT
            NAME_CLIENT_TYPE,
            COUNT(*) AS total_applications,

            SUM(
                CASE
                    WHEN NAME_CONTRACT_STATUS = 'Approved'
                    THEN 1 ELSE 0
                END
            ) AS approved_applications

        FROM loan_applications
    """ + approval_client_conditions + """
        GROUP BY NAME_CLIENT_TYPE
    """)

    approval_client_df = pd.read_sql(
        approval_client_query,
        engine,
        params={"loan_type": loan_type}
    )

    if not approval_client_df.empty:

        approval_client_df["approval_rate"] = (
            approval_client_df["approved_applications"]
            / approval_client_df["total_applications"]
            * 100
        )

        approval_client_df["approval_rate"] = (
            approval_client_df["approval_rate"].round(2)
        )

        st.bar_chart(
            approval_client_df,
            x="NAME_CLIENT_TYPE",
            y="approval_rate"
        )

        st.dataframe(
            approval_client_df,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No approval data available for client types.")


    # --------------------------------------------------
    # 12. APPLICATION STATUS BY LOAN TYPE
    # --------------------------------------------------

    st.divider()
    st.header("6. Application Status by Loan Type")

    loan_status_query = text("""
        SELECT
            NAME_CONTRACT_TYPE,
            NAME_CONTRACT_STATUS,
            COUNT(*) AS total_applications
        FROM loan_applications
    """ + all_conditions + """
        GROUP BY
            NAME_CONTRACT_TYPE,
            NAME_CONTRACT_STATUS
    """)

    loan_status_df = pd.read_sql(
        loan_status_query,
        engine,
        params=filter_params
    )

    if not loan_status_df.empty:

        loan_status_pivot = loan_status_df.pivot(
            index="NAME_CONTRACT_TYPE",
            columns="NAME_CONTRACT_STATUS",
            values="total_applications"
        ).fillna(0)

        st.bar_chart(loan_status_pivot)

        st.dataframe(
            loan_status_df,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No application status data available.")


    # --------------------------------------------------
    # 13. APPLICATION AMOUNT ANALYSIS
    # --------------------------------------------------

    st.divider()
    st.header("7. Application Amount Analysis")

    application_amount_query = text("""
        SELECT
            NAME_CONTRACT_TYPE,
            ROUND(
                COALESCE(AVG(AMT_APPLICATION), 0),
                2
            ) AS average_application_amount
        FROM loan_applications
    """ + all_conditions + """
        GROUP BY NAME_CONTRACT_TYPE
    """)

    application_amount_df = pd.read_sql(
        application_amount_query,
        engine,
        params=filter_params
    )

    if not application_amount_df.empty:

        st.bar_chart(
            application_amount_df,
            x="NAME_CONTRACT_TYPE",
            y="average_application_amount"
        )

        st.dataframe(
            application_amount_df,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No application amount data available.")


    # --------------------------------------------------
    # 14. CREDIT AMOUNT ANALYSIS
    # --------------------------------------------------

    st.divider()
    st.header("8. Credit Amount Analysis")

    credit_amount_query = text("""
        SELECT
            NAME_CONTRACT_TYPE,
            ROUND(
                COALESCE(AVG(AMT_CREDIT), 0),
                2
            ) AS average_credit_amount
        FROM loan_applications
    """ + all_conditions + """
        GROUP BY NAME_CONTRACT_TYPE
    """)

    credit_amount_df = pd.read_sql(
        credit_amount_query,
        engine,
        params=filter_params
    )

    if not credit_amount_df.empty:

        st.bar_chart(
            credit_amount_df,
            x="NAME_CONTRACT_TYPE",
            y="average_credit_amount"
        )

        st.dataframe(
            credit_amount_df,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No credit amount data available.")


    # --------------------------------------------------
    # 15. SUCCESS MESSAGE
    # --------------------------------------------------

    st.success("Dashboard data retrieved successfully from MySQL!")


except Exception as e:

    st.error(f"Dashboard error: {e}")


finally:

    if engine is not None:
        engine.dispose()