import requests
import json
import time
from kafka import KafkaProducer

# ✅ API and Kafka config
API_KEY = "fd4d222b2ffb57a9a8ce94b7914fdb3f"
CITY = "Bangalore"
KAFKA_TOPIC = "weather-topic"   # match with consumer
KAFKA_BOOTSTRAP_SERVERS = "localhost:9092"

# ✅ Kafka producer setup
producer = KafkaProducer(
    bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

# ✅ Function to fetch weather data
def fetch_weather():
    url = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"
    try:
        response = requests.get(url)
        data = response.json()

        if "weather" not in data or "main" not in data or "wind" not in data:
            print("❌ API response missing expected keys!")
            print(data)
            return None

        weather = {
            "city": data.get("name", CITY),
            "description": data["weather"][0]["description"],
            "temperature": data["main"]["temp"],
            "humidity": data["main"]["humidity"],
            "wind_speed": data["wind"]["speed"]
        }
        return weather
    except Exception as e:
        print("❌ Error fetching weather:", e)
        return None

# ✅ Main loop to send data every 10 seconds
while True:
    weather_data = fetch_weather()
    if weather_data:
        producer.send(KAFKA_TOPIC, weather_data)
        print(f"📤 Sent: {weather_data}")
    else:
        print("⚠️ Skipped due to API issue.")
    time.sleep(10)
