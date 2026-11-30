# Import de la librairie pandas
import pandas as pd
# Import de la fonction "create_engine" de la librairie SQLAlchemy
from sqlalchemy import create_engine
from sqlalchemy import text
import logging


# Construire une fonction "extract" qui, à partir du chemin d'un fichier et du delimiter, charge ce dernier dans un DataFrame.
def extract(file_path: str, file_delimiter: str):
    return pd.read_csv(filepath_or_buffer=file_path, delimiter=file_delimiter)

# Construire une fonction "load" qui, à partir d'un DataFrame et le nom d'une table, 
# créée la table dans la base de données. Si la table existe déjà, on remplace les données.
def load(data_frame: pd.DataFrame, table_name: str):
    engine = create_engine('sqlite:///data_warehouse.sqlite')
    data_frame.to_sql(name=table_name, con=engine, if_exists='replace')

# Construire une fonction "transform" qui, à partir d'un nom de table source  et d'un nom de table destination,
# supprime les lignes qui ne contiennent pas de commentaire, garde uniquement les colonnes 'Id' et 'review'
# et écrit les résultats dans la table de destination
def transform(source_table: str, target_table: str):
    engine = create_engine('sqlite:///data_warehouse.sqlite')
    connection = engine.connect()
    query = text(f"""
        CREATE TABLE {target_table} AS
            SELECT Id, review
            FROM {source_table}
            WHERE review IS NOT NULL;
        """)
    connection.execute(query)


def elt_pipeline(file_path: str, file_delimiter: str, table_extract_name: str, table_tfm_name: str):
    """Pipeline ELT complet."""
    logging.info("Démarrage du pipeline ELT")
    data = extract(file_path, file_delimiter)
    logging.info("Extraction terminée")
    load(data, table_extract_name)
    logging.info("Chargement terminé")
    transform(table_extract_name, table_tfm_name)
    logging.info("Transformation terminée")
    return True
