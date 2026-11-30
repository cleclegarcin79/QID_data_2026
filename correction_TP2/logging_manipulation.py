# Imports
import logging
import os
import pandas as pd

########################## 1 ##########################
# Configuration des logs
logging.basicConfig(format='%(levelname)s : %(message)s', 
                    level=logging.INFO)

# Construire une fonction "extract" qui, à partir du chemin d'un fichier et du delimiter, charge ce dernier dans un DataFrame.
def extract(file_path: str, file_delimiter: str):
    return pd.read_csv(filepath_or_buffer=file_path, delimiter=file_delimiter)

# Construire une fonction "transform" qui, à partir d'un DataFrame, applique le filtre réalisé dans 2
# Ajout de logs
def transform(data_frame: pd.DataFrame):
    transform_df = data_frame.loc[~data_frame.review.isna(), :]
    # Créer une log d'information au regard du 1er filtre
    logging.info('Filtered NA values')
    transform_df = transform_df.loc[:, ['Id', 'review']]
    # Créer une log d'information au regard du second filtre
    logging.info("Columns 'Id' and 'Review' selected")
    
    # Créer deux logs de debug en retournant la dimension du DataFrame avant 
    # et après le filtre
    logging.debug(f"Taille du DataFrame avant transformation : {data_frame.shape}")
    logging.debug(f"Taille du DataFrame après transformation : {transform_df.shape}")
    
    return transform_df


# Extraire les données depuis le fichier "data/avis_film_fr_sample.csv"
extracted_data = extract(file_path="data/avis_film_fr_sample.csv", file_delimiter=';')
extracted_data.head()

# Transformer les données
transformed_data = transform(data_frame=extracted_data)

########################## 2 ##########################
# Modifier le pipeline d'extraction pour mettre en place un try/catch sur la non existence 
# d'un fichier. 
try:
	# Essayer de lire le fichier qui n'existe pas
    raw_sales_data = extract("data/avis_film_en_sample.csv", file_delimiter=';')
	
# Attraper une exception FileNotFoundError
except FileNotFoundError as file_not_found:
	# Ecrire une log d'erreur en utilisant l'exception
	logging.error(file_not_found)

########################## 3 ##########################
# Extraire les données depuis le fichier "data/avis_film_fr_sample.csv"
extracted_data = extract(file_path="data/avis_film_fr_sample.csv", file_delimiter=';')
extracted_data.head()

# Ecrire les données au format csv sans la colonne Id
extracted_data.drop('Id', axis=1).to_csv("data/avis_film_fr_sample_without_id.csv", sep=';')

# Construire une fonction "transform" qui, à partir d'un DataFrame, applique le filtre réalisé dans 2
# Ajout de logs
def transform(data_frame: pd.DataFrame):
    transform_df = data_frame.loc[~data_frame.review.isna(), :]
    # Créer une log d'information au regard du 1er filtre
    logging.info('Filtered NA values')
    transform_df = transform_df.loc[:, ['Id', 'review']]
    # Créer une log d'information au regard du second filtre
    logging.info("Columns 'Id' and 'Review' selected")
    
    # Créer deux logs de debug en retournant la dimension du DataFrame avant 
    # et après le filtre
    logging.debug(f"Taille du DataFrame avant transformation : {data_frame.shape}")
    logging.debug(f"Taille du DataFrame après transformation : {transform_df.shape}")
    
    return transform_df


# Extraire les données depuis le fichier "data/avis_film_fr_sample.csv"
extracted_data = extract(file_path="data/avis_film_fr_sample_without_id.csv", file_delimiter=';')
extracted_data.head()

# Transformer les données
try:
    transformed_data = transform(data_frame=extracted_data)
    logging.info("Transformation des données avec succès")
# Attraper une exception KeyError
except KeyError as ke:
    logging.warning(f"{ke}: La colonne 'Id' n'existe pas dans les données")
    
    # Créer une colonne "Id" si elle n'est pas présente
    extracted_data["Id"] = [i for i in range(extracted_data.shape[0])]
    transformed_data = transform(data_frame=extracted_data)
