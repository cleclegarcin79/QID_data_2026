from datetime import datetime, timedelta
from airflow import DAG

# (c) Arguments par défaut du DAG
default_args = {
    "owner": "patxi_bidart", # propriétaire
    "start_date": datetime(2026, 11, 30), # date de début
    "retries": 1, # nombre de relances en cas d'échec
    "retry_delay": timedelta(minutes=1), # délai entre deux relances
}

# (d) DAG qui ne fait rien
with DAG(
    "init_first_dag",
    default_args=default_args,
    schedule="@daily", # fréquence de déclenchement : une fois par jour
    catchup=False, # ne pas rattraper les exécutions passées
) as dag: # le ":" permet d'éviter l'affichage d'une erreur
    pass