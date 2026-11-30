import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="Smart Motor Monitor",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.title("⚙️ Smart Motor Health Monitoring Dashboard")
st.caption("Industrial Digitalization | Simulated Sensor Data")

if not os.path.exists("motor_data.csv"):
    st.error("motor_data.csv not found. Run motor_monitor.py first.")
    st.stop()

df = pd.read_csv("motor_data.csv")

if df.empty:
    st.warning("No sensor data available.")
    st.stop()

# KPI Metrics
total = len(df)
normal = (df["Overall_Status"] == "Normal").sum()
warning = (df["Overall_Status"] == "Warning").sum()
critical = (df["Overall_Status"] == "Critical").sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Readings", total)
col2.metric("Normal", normal)
col3.metric("Warning", warning)
col4.metric("Critical", critical)

st.divider()

# Temperature chart
st.subheader("🌡️ Motor Temperature")

st.line_chart(df["Temperature_C"])

# Vibration chart
st.subheader("📳 Motor Vibration")

st.line_chart(df["Vibration_mm_s"])

st.divider()

# Sensor data
st.subheader("📊 Sensor Reading History")

display_df = df.copy()
display_df.insert(0, "Reading No.", range(1, len(display_df) + 1))
st.dataframe(display_df, use_container_width=True, hide_index=True)
# st.dataframe(df, use_container_width=True)
# st.dataframe(df.reset_index(drop=True).rename_axis("Reading No.").reset_index().assign(**{"Reading No.": lambda x: x.index + 1}), use_container_width=True)

# Scenario analysis
st.subheader("🔍 Scenario Analysis")

st.bar_chart(df["Scenario"].value_counts())

# st.caption(
#     "Educational simulation only. "
#     "Sensor values and thresholds are not real industrial measurements."
# )
st.info(
    "ℹ️ Prototype notice: This dashboard uses simulated motor sensor data. "
    "Temperature and vibration thresholds are illustrative and are not "
    "validated industrial safety limits."
)