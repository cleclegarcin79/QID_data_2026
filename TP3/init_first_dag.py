from airflow import DAG
from datetime import datetime

default_args = {
    'owner': 'Tao_Roy',
    'start_date': datetime(2025, 1, 12),
    'retries': 1,
}

with DAG(
    dag_id="init_first_dag",
    default_args=default_args,
    schedule="@daily",
    catchup=False
) as dag:
    pass