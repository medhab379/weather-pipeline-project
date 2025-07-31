# 🌦 Real-Time Weather Data Pipeline Project

## 🔍 Project Overview

This end-to-end data pipeline continuously collects real-time weather data using the OpenWeather API, processes it with Kafka, stores it in PostgreSQL, and visualizes trends on a real-time Streamlit dashboard. Apache Airflow automates the entire pipeline.

### 🎯 Goal
To demonstrate strong data engineering and analytics skills through a real-time project using industry-grade tools and best practices.

---

## 🧰 Tech Stack

| Component     | Tool/Technology          |
|---------------|--------------------------|
| Data Source   | OpenWeatherMap API       |
| Messaging     | Apache Kafka             |
| Storage       | PostgreSQL               |
| Orchestration | Apache Airflow           |
| Dashboard     | Streamlit                |
| Language      | Python                   |

---

## 🧱 Project Structure
weather_pipeline_project/ ├── airflow_dags/ │   └── kafka_weather_pipeline.py ├── dashboard/ │   └── streamlit_app.py ├── kafka/ │   ├── weather_producer_kafka.py │   └── weather_consumer.py ├── utils/ │   └── db_connection.py ├── requirements.txt └── README.md

---

## ⚙ How It Works

1. *Producer* (weather_producer_kafka.py): Fetches weather data from OpenWeather API and sends it to Kafka topic.
2. *Consumer* (weather_consumer.py): Reads data from Kafka and stores it into a PostgreSQL database.
3. *Airflow DAG*: Automates the above processes using scheduled tasks.
4. *Streamlit Dashboard*: Auto-refreshing real-time dashboard showing weather trends.

---

## 📊 Dashboard Features

- Dark theme with sky animation
- Auto-refresh every 30 seconds
- Toggleable trendline
- Voice alerts for real-time changes
- Clean and recruiter-friendly design

---

## 🚀 How to Run

1. Install dependencies:
   ```bash
   pip install -r requirements.txt


2. Start Kafka and PostgreSQL locally


3. Run the Airflow scheduler and webserver:
airflow scheduler
airflow webserver


4. Start Streamlit dashboard
cd dashboard
streamlit run streamlit_app.py


Skills Demonstrated

Real-time data pipeline design

Kafka & streaming architecture

Workflow orchestration with Airflow

API integration & ETL

Data visualization with Streamlit
