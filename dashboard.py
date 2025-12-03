import streamlit as st
import pandas as pd
import time

from db.mssql_conn import get_mssql_engine
from db.oracle_conn import get_oracle_conn
from queries.mssql_queries import TOP_PARTS
from queries.oracle_queries import TOP_ITEMS
from utils.sanitize import sanitize_dataframe

# # Page title
st.title("Real-Time Dashboard: MSSQL + Oracle")

placeholder = st.empty()

# Sidebar refresh interval
refresh_interval = st.sidebar.number_input("Refresh interval (seconds)", min_value=1, value=10)

# Create tabs ONCE
tab_mssql, tab_oracle,tab_new = st.tabs(["MSSQL Data", "Oracle Data","New"])

# Create placeholders for tables inside tabs
with tab_mssql:
    mssql_placeholder = st.empty()
with tab_oracle:
    oracle_placeholder = st.empty()
with tab_new:
    new_placeholder = st.empty()
# Continuous refresh loop
while True:
    try:
        # ---- Fetch MSSQL Data ----
        mssql_engine = get_mssql_engine()
        with mssql_engine.connect() as conn:
            df_mssql = pd.read_sql(TOP_PARTS, conn)
        df_mssql = sanitize_dataframe(df_mssql)

        # ---- Fetch Oracle Data ----
        oracle_conn = get_oracle_conn()
        df_oracle = pd.read_sql(TOP_ITEMS, con=oracle_conn)
        df_oracle = sanitize_dataframe(df_oracle)
        oracle_conn.close()

        # ---- Update placeholders (no new components created) ----
        mssql_placeholder.dataframe(df_mssql)
        oracle_placeholder.dataframe(df_oracle)
        

        time.sleep(10)  # refresh every 10 seconds

    except Exception as e:
        st.error(f"Error fetching data: {e}")

    # Wait before next refresh
    time.sleep(refresh_interval)
