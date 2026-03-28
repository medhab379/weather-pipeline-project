from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

default_args = {
    'owner': 'medha',
    'depends_on_past': False,
    'start_date': datetime(2025, 7, 28),
    'retries': 1,
    'retry_delay': timedelta(minutes=1),
}

dag = DAG(
    'weather_data_pipeline',
    default_args=default_args,
    description='Weather Kafka to PostgreSQL with Airflow',
    schedule_interval='@hourly',  # You can change to @hourly later
    catchup=False,
)

run_producer = BashOperator(
    task_id='run_producer',
    bash_command='python3 ~/airflow/dags/weather_producer_kafka.py',
    dag=dag,
)

run_consumer = BashOperator(
    task_id='run_consumer',
    bash_command='python3 ~/airflow/dags/weather_consumer.py',
    dag=dag,
)

run_producer >> run_consumer
