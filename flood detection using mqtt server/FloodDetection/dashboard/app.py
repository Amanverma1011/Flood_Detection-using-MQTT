import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px
import os

from streamlit_autorefresh import st_autorefresh

# --------------------------------------------------
# AUTO REFRESH
# --------------------------------------------------

st_autorefresh(
    interval=2000,
    key="mqtt_refresh"
)

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="Flood Monitoring Center",
    page_icon="🌊",
    layout="wide"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

[data-testid="stAppViewContainer"]{
    background-color:#0f172a;
}

[data-testid="stHeader"]{
    background:transparent;
}

h1,h2,h3{
    color:white;
}

.metric-card{
    background:#1e293b;
    padding:20px;
    border-radius:15px;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# DATABASE PATH
# --------------------------------------------------

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

DB_PATH = os.path.join(
    BASE_DIR,
    "data",
    "flood.db"
)

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

try:

    conn = sqlite3.connect(DB_PATH)

    df = pd.read_sql_query(
        "SELECT * FROM sensor_data ORDER BY id ASC",
        conn
    )

    conn.close()

except Exception as e:

    st.error(f"Database Error: {e}")
    st.stop()

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("🌊 Real-Time Flood Detection Dashboard")

st.success("🟢 MQTT Broker Connected")

# --------------------------------------------------
# CHECK DATA
# --------------------------------------------------

if len(df) == 0:

    st.warning("No Sensor Data Available")

    st.stop()

# --------------------------------------------------
# LATEST RECORD
# --------------------------------------------------

latest = df.iloc[-1]

water_level = latest["water_level"]
rainfall = latest["rainfall"]
status = latest["status"]

# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------

col1,col2,col3,col4 = st.columns(4)

with col1:
    st.metric(
        "Water Level",
        f"{water_level} cm"
    )

with col2:
    st.metric(
        "Rainfall",
        f"{rainfall} mm"
    )

with col3:
    st.metric(
        "Status",
        status
    )

with col4:
    st.metric(
        "Messages",
        len(df)
    )

# --------------------------------------------------
# ALERT SECTION
# --------------------------------------------------

if status == "Danger":

    st.error(
        "🚨 FLOOD ALERT - WATER LEVEL CRITICAL"
    )

elif status == "Warning":

    st.warning(
        "⚠ WATER LEVEL RISING"
    )

else:

    st.success(
        "✅ CONDITIONS NORMAL"
    )

st.markdown("---")

# --------------------------------------------------
# GRAPH ROW
# --------------------------------------------------

left,right = st.columns(2)

with left:

    fig1 = px.line(
        df.tail(50),
        x="timestamp",
        y="water_level",
        title="Water Level Trend",
        markers=True
    )

    fig1.update_layout(
        paper_bgcolor="#0f172a",
        plot_bgcolor="#0f172a",
        font_color="white"
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

with right:

    fig2 = px.line(
        df.tail(50),
        x="timestamp",
        y="rainfall",
        title="Rainfall Trend",
        markers=True
    )

    fig2.update_layout(
        paper_bgcolor="#0f172a",
        plot_bgcolor="#0f172a",
        font_color="white"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

# --------------------------------------------------
# STATUS PIE CHART
# --------------------------------------------------

status_df = (
    df["status"]
    .value_counts()
    .reset_index()
)

status_df.columns = [
    "Status",
    "Count"
]

fig3 = px.pie(
    status_df,
    names="Status",
    values="Count",
    title="Flood Status Distribution"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

# --------------------------------------------------
# MQTT MESSAGE TABLE
# --------------------------------------------------

st.subheader("📡 Recent MQTT Messages")

st.dataframe(
    df.tail(20),
    use_container_width=True,
    height=400
)

# --------------------------------------------------
# LAST UPDATE
# --------------------------------------------------

st.info(
    f"Last Updated : {latest['timestamp']}"
)

# --------------------------------------------------
# CSV EXPORT
# --------------------------------------------------

csv = df.to_csv(
    index=False
)

st.download_button(
    label="⬇ Download CSV",
    data=csv,
    file_name="flood_data.csv",
    mime="text/csv"
)