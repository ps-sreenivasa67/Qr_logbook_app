import streamlit as st
import pandas as pd

st.title("📘 Logbook Tracking System")

# Load Excel
df = pd.read_excel("logbook_master.xlsx", engine="openpyxl")

# Get log_id from URL
query_params = st.query_params
log_id = query_params.get("log_id")

if log_id:
    log_id = log_id[0]

    record = df[df["Log_ID"] == log_id]

    if not record.empty:
        st.success(f"Logbook Found: {log_id}")
        st.dataframe(record)
    else:
        st.error("Logbook not found")

else:
    st.warning("Scan QR code to view logbook details")