import pandas as pd
import streamlit as st
import os

LOG_FILE = "logs/usage_log.csv"


def show_dashboard():

    st.title("📊 LLMOps Dashboard")

    if not os.path.exists(LOG_FILE):

        st.warning("No logs available yet.")

        return

    df = pd.read_csv(LOG_FILE)

    # -----------------------
    # Metrics
    # -----------------------

    total_requests = len(df)

    avg_response = df["Response Time"].mean()

    success = len(df[df["Status"] == "Success"])

    failed = len(df[df["Status"] != "Success"])

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Requests", total_requests)

    col2.metric("Avg Response Time", f"{avg_response:.2f}s")

    col3.metric("Successful", success)

    col4.metric("Failed", failed)

    st.divider()

    # -----------------------
    # Feature Usage
    # -----------------------

    st.subheader("Feature Usage")

    usage = df["Feature"].value_counts()

    st.bar_chart(usage)

    st.divider()

    # -----------------------
    # Recent Logs
    # -----------------------

    st.subheader("Recent Logs")

    st.dataframe(df.tail(10), use_container_width=True)