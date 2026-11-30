# Import de la librairie pandas
import pandas as pd

########################## 1 ##########################
# Lire le fichier csv qui se trouve dans le répertoire data
df = pd.read_csv(filepath_or_buffer="data/avis_film_fr_sample.csv", delimiter=';', header=0)

# S'assurer que le fichier s'est correctement chargé
df.head()

# Afficher les 10 première ligne du DataFrame
df.head(10)

########################## 2 ##########################
# Afficher la dimension du DataFrame
print(df.shape)

# Supprimer les lignes qui ne contiennent pas de commentaire
transform_df = df.loc[~df.review.isna(), :]

# Garder uniquement les colonnes 'Id' et 'review'
transform_df = transform_df.loc[:, ['Id', 'review']]

# Afficher la dimension du DataFrame transformé
print(transform_df.shape)

########################## 3 ##########################
# Ecrire le DataFrame transformé dans le répertoire output, il doit contenir le séparateur ';' et ne doit pas inclure les indexes du DataFrame
# Aide : s'aider de la librairie os pour créer le repertoire si il n'existe pas
import os
os.makedirs("output", exist_ok=True)
transform_df.to_csv("output/avis_film_fr_sample_transform.csv", sep=';', index=False)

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

# Extraire les données depuis le fichier "data/avis_film_fr_sample.csv"
extracted_data = extract(file_path="data/avis_film_fr_sample.csv", file_delimiter=';')
extracted_data.head()

# Transformer les données
transformed_data = transform(data_frame=extracted_data)

# Chargement des données transformées dans le chemin "output/avis_film_fr_sample_transform.csv"
load(data_frame=transformed_data, target_name="avis_film_fr_sample_transform.csv")

