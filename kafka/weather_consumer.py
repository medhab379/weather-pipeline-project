from kafka import KafkaConsumer
import json
import psycopg2
from datetime import datetime

# PostgreSQL configuration
DB_NAME = "postgres"
DB_USER = "postgres"
DB_PASSWORD = "system"
DB_HOST = "localhost"
DB_PORT = "5432"

# Connect to PostgreSQL
try:
    conn = psycopg2.connect(
        dbname=DB_NAME, user=DB_USER, password=DB_PASSWORD,
        host=DB_HOST, port=DB_PORT
    )
    cursor = conn.cursor()

    # Create table if it doesn't exist
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS weather_data (
            id SERIAL PRIMARY KEY,
            city VARCHAR(50),
            description TEXT,
            temperature FLOAT,
            humidity INT,
            wind_speed FLOAT,
            timestamp TIMESTAMPTZ DEFAULT NOW()
        )
    """)
    conn.commit()
    print("✅ Connected to PostgreSQL and ensured table exists.")
except Exception as e:
    print("❌ Failed to connect to PostgreSQL:", e)
    exit(1)

# Connect to Kafka
try:
    consumer = KafkaConsumer(
        'weather-topic',
        bootstrap_servers='localhost:9092',
        value_deserializer=lambda m: json.loads(m.decode('utf-8'))
    )
    print("✅ Listening for weather data...\n")
except Exception as e:
    print("❌ Failed to connect to Kafka:", e)
    exit(1)

# Consume messages and store them in PostgreSQL
for message in consumer:
    data = message.value
    print("📥 Received:", data)

    # ✅ Generate real-time timestamp here
    current_timestamp = datetime.now()

    try:
        cursor.execute("""
            INSERT INTO weather_data (city, description, temperature, humidity, wind_speed, timestamp)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (
            data.get('city'),
            data.get('description'),
            data.get('temperature'),
            data.get('humidity'),
            data.get('wind_speed'),
            current_timestamp
        ))
        conn.commit()
        print(f"✅ Inserted into PostgreSQL at {current_timestamp}.\n")
    except Exception as e:
        print("❌ Failed to insert data:", e)
