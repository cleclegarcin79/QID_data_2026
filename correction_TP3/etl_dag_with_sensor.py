from utils.first_etl import etl_pipeline
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.email import EmailOperator
from airflow.sensors.filesystem import FileSensor

from datetime import datetime

# Création du dictionnaire default_args
default_args = {
  'owner' : 'cgarcin',
  'start_date': datetime(2025, 1, 14),
  'schedule' : '@daily',
  'retries': 2,
  'email': ['clementgarcin4@gmail.com'],
  'email_on_failure': True,
  'email_on_success': True
}

# Créer un instance de DAG qui ne fait rien
with DAG("sensor_extract_info", 
         default_args=default_args) as etl_dag:
      
    file_detect = FileSensor(
        task_id='file_sensor_task',
        filepath='/Users/Professionel/Documents/ENSAR/Git/ensar_courses/UE12_Qualité_Intégrité_et_disponibilité_des_données/TP3/data/avis_film_fr_sample.csv',
        mode='poke',
        poke_interval=30,
        timeout=90)
      
    extract_task = PythonOperator(
            task_id='extract_task_info',
            python_callable=etl_pipeline,
            op_kwargs={'file_path': "data/avis_film_fr_sample.csv",
                      'file_delimiter': ';',
                      'target_name': 'transformed_reviews.csv'}
    )
    email_task = EmailOperator(
      task_id='email_manager',
      to='clementgarcin4@gmail.com',
      subject='Fin du pipeline ETL',
      html_content='Ci-joint le fichier transformé.',
      files=['output/transformed_reviews.csv']
    )
    
    file_detect >> extract_task >> email_task
    
# Ligne de commande : airflow dags test sensor_extract_info