# Imports des librairies
from airflow import DAG
from datetime import datetime

# Création du dictionnaire default_args
default_args = {
  'start_date': datetime(2025, 1, 14),
  'retries': 2
}

# Créer un instance de DAG qui ne fait rien
with DAG("example_etl", default_args=default_args) as etl_dag:
    pass