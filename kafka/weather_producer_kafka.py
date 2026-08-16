import os
import sys
import requests
import json
from kafka import KafkaProducer

API_KEY = os.environ.get("OWM_API_KEY")        # from env, not hardcoded
CITY = os.environ.get("CITY", "Bangalore")
KAFKA_TOPIC = "weather-topic"
KAFKA_BOOTSTRAP_SERVERS = os.environ.get("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")

def fetch_weather():
    url = (
        f"http://api.openweathermap.org/data/2.5/weather"
        f"?q={CITY}&appid={API_KEY}&units=metric"
    )
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    data = response.json()

    if not all(k in data for k in ("weather", "main", "wind")):
        raise ValueError(f"Unexpected API response: {data}")

    return {
        "city": data.get("name", CITY),
        "description": data["weather"][0]["description"],
        "temperature": data["main"]["temp"],
        "humidity": data["main"]["humidity"],
        "wind_speed": data["wind"]["speed"]
    }

def main():
    producer = KafkaProducer(
        bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
        value_serializer=lambda v: json.dumps(v).encode("utf-8"),
        acks='all',                 # wait for broker ack — durability
        retries=3
    )
    weather_data = fetch_weather()
    future = producer.send(KAFKA_TOPIC, weather_data)
    future.get(timeout=10)          # block until confirmed delivered
    producer.flush()
    producer.close()
    print(f"✅ Sent: {weather_data}")

if __name__ == "__main__":
    # --once flag so Airflow gets a clean exit; remove for local continuous mode
    if "--once" in sys.argv or True:
        main()
