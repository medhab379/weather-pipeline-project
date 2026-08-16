from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

default_args = {
    'owner': 'medha',
    'retries': 2,
    'retry_delay': timedelta(minutes=1)
}

with DAG(
    dag_id='kafka_weather_pipeline',
    default_args=default_args,
    description='Trigger weather producer to fetch and publish to Kafka',
    start_date=datetime(2025, 7, 1),
    schedule_interval='*/30 * * * *',   # every 30s via cron (use timedelta(seconds=30) if Airflow 2.4+)
    catchup=False
) as dag:

    run_producer = BashOperator(
        task_id='run_kafka_producer',
        bash_command='python3 /mnt/d/Sky\\ Stream/kafka_producer/weather_producer.py --once',
        env={
            'KAFKA_BOOTSTRAP_SERVERS': 'localhost:9092',
            'OWM_API_KEY': '{{ var.value.owm_api_key }}'   # store in Airflow Variables, not code
        }
    )

    run_producer
