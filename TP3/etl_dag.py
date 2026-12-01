""" # Ancienne version
from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.email import EmailOperator
from airflow.operators.python import PythonOperator

from utils.first_etl import extract

default_args = {
    "owner": "patxi_bidart",
    "start_date": datetime(2026, 11, 30),
    "retries": 1,
    "retry_delay": timedelta(minutes=1),
}


def run_extract():
    df = extract("/workspaces/QID_data_2026/data/avis_film_fr_sample.csv", ";")
    print(f"Données chargées : {df.shape}")



# Envoyer un mail via GMAIL """

""" export AIRFLOW__WEBSERVER__ENABLE_PROXY_FIX=True
uv run airflow standalone """

""" with DAG("etl_dag", default_args=default_args, schedule="@daily", catchup=False) as dag:
    extract_task = PythonOperator(
        task_id="extract",
        python_callable=run_extract,
    )

    email_task = EmailOperator(
        task_id="send_email",
        to="fcbpatxi64@gmail.com",   #adresse univ
        subject="Airflow - etl_dag terminé",
        html_content="<p>L'extraction des données s'est bien déroulée.</p>",
    )

    extract_task >> email_task """

# Partie 3

from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.email import EmailOperator
from airflow.operators.python import PythonOperator

from utils.first_etl import OUTPUT_DIR, etl_pipeline

SOURCE_FILE = "/workspaces/QID_data_2026/data/avis_film_fr_sample.csv"
TARGET_NAME = "avis_film_fr_sample_transform.csv"

default_args = {
    "owner": "patxi_bidart",
    "start_date": datetime(2026, 11, 30),
    "retries": 0, # 0 pour avoir l'échec tout de suite
    "email": ["fcbpatxi64@gmail.com"], # destinataire des alertes
    "email_on_failure": True, # mail si une tâche échoue
    "email_on_retry": False,
}

with DAG("etl_dag", default_args=default_args, schedule="@daily", catchup=False) as dag:
    etl_task = PythonOperator(
        task_id="etl_pipeline",
        python_callable=etl_pipeline,
        op_kwargs={"file_path": SOURCE_FILE, "target_name": TARGET_NAME},
    )

    email_task = EmailOperator(
        task_id="send_email",
        to="fcbpatxi64@gmail.com",
        subject="Airflow - fichier transformé",
        html_content="<p>L'ETL est terminé, le fichier transformé est en pièce jointe.</p>",
        files=[f"{OUTPUT_DIR}/{TARGET_NAME}"],
    )

    etl_task >> email_task
