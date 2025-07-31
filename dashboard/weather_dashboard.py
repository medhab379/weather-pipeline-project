import streamlit as st
import pandas as pd
import psycopg2
import plotly.express as px
import time
from datetime import datetime, timedelta
import pytz

# ---- Streamlit Page Config ----
st.set_page_config(
    page_title="Real-Time Weather Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
    <style>
    .main {background-color: #0E1117; color: white;}
    .css-1d391kg {color: white;}
    .block-container {padding: 2rem;}
    </style>
""", unsafe_allow_html=True)

st.title("⛅ Real-Time Weather Dashboard")
st.markdown("#### Updated every 30 seconds | Powered by Kafka, Airflow & PostgreSQL")

# ---- Sidebar Controls ----
with st.sidebar:
    st.header("Controls ⚙")
    show_trend = st.toggle("Show Trendline", value=True)

# ---- Database Connection ----
@st.cache_resource
def get_connection():
    return psycopg2.connect(
        host="localhost",
        port=5432,
        database="postgres",      # <-- update accordingly
        user="postgres",       # <-- update accordingly
        password="system"    # <-- update accordingly
    )

conn = get_connection()

# ---- Fetch Data from PostgreSQL ----
query = "SELECT * FROM weather_data ORDER BY timestamp DESC LIMIT 100"
df = pd.read_sql(query, conn)

# ---- Preprocess ----
df['timestamp'] = pd.to_datetime(df['timestamp'])
df['timestamp'] = df['timestamp'].dt.tz_convert('Asia/Kolkata')  # ✅ Convert UTC to IST
df = df.sort_values('timestamp')

# ---- Add Summary Column ----
def generate_summary(row):
    return (
        f"{row['city']}: {row['description']}, "
        f"{row['temperature']:.1f}°C, "
        f"{row['humidity']}% humidity, "
        f"{row['wind_speed']} km/h wind."
    )

df['summary'] = df.apply(generate_summary, axis=1)

# ---- Emoji Mapping for Conditions ----
def get_weather_emoji(description):
    d = description.lower()
    if "cloud" in d:
        return "☁"
    elif "sun" in d or "clear" in d:
        return "☀"
    elif "rain" in d:
        return "🌧"
    elif "storm" in d or "thunder" in d:
        return "⛈"
    elif "mist" in d or "fog" in d:
        return "🌫"
    else:
        return "🌡"

# ---- Weather Snapshot (Last 3 Unique Cities) ----
st.markdown("### 🌍 Live Weather Conditions Snapshot")
latest_snapshot = df.drop_duplicates(subset='city', keep='first').head(3)

cols = st.columns(3)
for i, row in latest_snapshot.iterrows():
    with cols[i % 3]:
        st.metric(
            label=f"{get_weather_emoji(row['description'])} {row['city']} ({row['timestamp'].strftime('%H:%M:%S')})",
            value=f"{row['temperature']}°C",
            delta=row['description'].capitalize()
        )

# ---- Display Table with Summary ----
st.markdown("### 📋 Latest Weather Summaries (IST)")
st.dataframe(df[['timestamp', 'summary']], use_container_width=True)

# ---- Plot Weather Trends ----
metrics = ['temperature', 'humidity', 'wind_speed']
chart_colors = {
    'temperature': 'orangered',
    'humidity': 'deepskyblue',
    'wind_speed': 'gold'
}

for metric in metrics:
    fig = px.line(df, x='timestamp', y=metric, title=f'{metric.capitalize()} Trend', markers=True)
    if show_trend:
        fig.update_traces(line_shape="spline", line_color=chart_colors[metric])
    else:
        fig.update_traces(line_shape="linear", line_color=chart_colors[metric])

    fig.update_layout(
        xaxis_title='Timestamp (IST)',
        yaxis_title=metric.capitalize(),
        template='plotly_dark',
        title_font_size=20,
        margin=dict(l=20, r=20, t=40, b=20),
        height=300
    )
    st.plotly_chart(fig, use_container_width=True)

# ---- Auto-refresh every 30s ----
st.markdown("⏱ Auto-refreshes every 30 seconds.")
time.sleep(30)
st.rerun()
