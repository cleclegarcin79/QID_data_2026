# Import de la librairie pandas
import pandas as pd
import os
import logging

########################## 4 ##########################
# Construire une fonction "extract" qui, à partir du chemin d'un fichier et du delimiter, charge ce dernier dans un DataFrame.
def extract(file_path: str, file_delimiter: str):
    return pd.read_csv(filepath_or_buffer=file_path, delimiter=file_delimiter)

# Construire une fonction "transform" qui, à partir d'un DataFrame, applique le filtre réalisé dans 2
def transform(data_frame: pd.DataFrame):
    return data_frame.loc[~data_frame.review.isna(), ['Id', 'review']]

# Construire une fonction "load" qui, à partir d'un DataFrame et d'un nom de fichier, écrit celui-ci au format csv dans le dossier "output".
def load(data_frame: str, target_name: str):
    os.makedirs("output", exist_ok=True)
    return data_frame.to_csv(f"output/{target_name}", sep=';', index=False)

def etl_pipeline(file_path: str, file_delimiter: str, target_name: str):
    """Pipeline ETL complet."""
    logging.info("Démarrage du pipeline ETL")
    data = extract(file_path, file_delimiter)
    logging.info("Extraction terminée")
    transformed_data = transform(data)
    logging.info("Transformation terminée")
    load(transformed_data, target_name)
    logging.info("Chargement terminé")
    return transformed_data


