import streamlit as st
import psycopg2
import pandas as pd
import time

# PostgreSQL connection
def get_connection():
    return psycopg2.connect(
        host="localhost",
        database="postgres",
        user="postgres",
        password="system"  # 🔁 Replace with your actual password
    )

# Fetch latest weather data
def get_weather_data():
    conn = get_connection()
    query = "SELECT * FROM weather_data ORDER BY timestamp DESC LIMIT 50"
    df = pd.read_sql(query, conn)
    conn.close()
    return df

# Streamlit app layout
st.set_page_config(page_title="🌦️ Real-Time Weather Dashboard", layout="wide")
st.title("🌍 Real-Time Weather Monitoring Dashboard")

placeholder = st.empty()


while True:
    df = get_weather_data()

    with placeholder.container():
        st.subheader("📈 Latest Weather Data")
        st.dataframe(df)

        st.subheader("🌡️ Temperature Trend")
        st.line_chart(df.sort_values('timestamp')['temperature'])

        st.subheader("💧 Humidity Trend")
        st.line_chart(df.sort_values('timestamp')['humidity'])

        st.subheader("🌬️ Wind Speed Trend")
        st.line_chart(df.sort_values('timestamp')['wind_speed'])

    time.sleep(10)  # refresh every 10 seconds
