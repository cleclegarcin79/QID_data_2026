from utils.first_etl import etl_pipeline
from utils.first_elt import elt_pipeline
from airflow import DAG
from airflow.operators.python import BranchPythonOperator, PythonOperator
from airflow.operators.email import EmailOperator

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

# Définition de la fonction pour mettre en place une branche entre ETL et ELT
def branch_func(**kwargs):
    """Fonction de branchement entre ETL et ELT. Si la minute actuelle est pair, on exécute ETL, sinon ELT."""
    if int(kwargs["ts"][14:16]) % 2 == 0:
        return "etl_task" 
    else :
        return "elt_task"


# Créer un instance de DAG qui ne fait rien
with DAG("branch_elt_etl", 
         default_args=default_args) as etl_dag:
    etl_task = PythonOperator(
            task_id='etl_task',
            python_callable=etl_pipeline,
            op_kwargs={'file_path': "data/avis_film_fr_sample.csv",
                      'file_delimiter': ';',
                      'target_name': 'transformed_reviews.csv'}
    )
    
    etl_email_task = EmailOperator(
      task_id='email_etl',
      to='clementgarcin4@gmail.com',
      subject='Fin du pipeline ETL',
      html_content='Ci-joint le fichier transformé.',
      files=['output/transformed_reviews.csv']
    )
    
    elt_task = PythonOperator(
            task_id='elt_task',
            python_callable=elt_pipeline,
            op_kwargs={'file_path': "data/avis_film_fr_sample.csv",
                      'file_delimiter': ';',
                      'table_extract_name' : 'avis_film_fr_sample',
                      'table_tfm_name' : 'avis_film_fr_sample_transform'}
    )
    
    elt_email_task = EmailOperator(
      task_id='email_elt',
      to='clementgarcin4@gmail.com',
      subject='Fin du pipeline ELT',
      html_content='Vérifier la base de données sqlite pour vérifier la bonne exécution du traitement.'
    )
    
    branch_task = BranchPythonOperator(
        task_id='branch_task',
        python_callable=branch_func,
        provide_context=True
    )
    
    branch_task >> etl_task >> etl_email_task
    branch_task >> elt_task >> elt_email_task

    
# Ligne de commande : airflow dags test branch_elt_etl