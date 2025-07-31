from airflow import DAG 
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

default_args = {
    'owner': 'medha',
    'retries': 1,
    'retry_delay': timedelta(minutes=1)
}

with DAG(
    dag_id='kafka_weather_pipeline',
    default_args=default_args,
    description='Run Kafka consumer to fetch and store weather data',
    start_date=datetime(2025, 7, 1),
    schedule_interval='*/15 * * * *',
    catchup=False
) as dag:

    run_consumer = BashOperator(
        task_id='run_kafka_consumer',
        bash_command='python3 /mnt/d/Sky\\ Stream/kafka_consumer/weather_consumer.py'
    )

    run_consumer


