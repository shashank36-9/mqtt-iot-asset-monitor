from pathlib import Path
import sqlite3
import pandas as pd
import streamlit as st

DB = Path("data/telemetry.db")
st.set_page_config(page_title="IoT Asset Monitor", layout="wide")
st.title("MQTT IoT Asset and Energy Monitor")
st.caption("Local educational prototype using simulated telemetry")

if not DB.exists():
    st.info("No telemetry database yet. Start the consumer and simulator first.")
    st.stop()

with sqlite3.connect(DB) as con:
    df = pd.read_sql_query("SELECT * FROM telemetry ORDER BY timestamp DESC", con)

if df.empty:
    st.info("The database is empty. Start the simulator and wait for messages.")
    st.stop()

site = st.sidebar.selectbox("Device", ["All"] + sorted(df.device_id.unique().tolist()))
view = df if site == "All" else df[df.device_id == site]
c1,c2,c3 = st.columns(3)
c1.metric("Devices", view.device_id.nunique())
c2.metric("Messages", len(view))
c3.metric("Latest voltage", f"{view.iloc[0].voltage_v:.2f} V")

st.subheader("Telemetry trends")
chart = view.sort_values("timestamp").set_index("timestamp")[["temperature_c","voltage_v","current_a"]]
st.line_chart(chart)
st.subheader("Latest messages")
st.dataframe(view.head(50), use_container_width=True)
