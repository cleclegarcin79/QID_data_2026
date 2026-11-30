# Import de la librairie pandas
import pandas as pd
import os

########################## 1 ##########################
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

# Lire le fichier fraîchement écrit
load_data = extract(file_path="output/avis_film_fr_sample_transform.csv", file_delimiter=';')

# S'assurer que le DataFrame est égale à celui transformé
transformed_data.equals(load_data)

########################## 2 ##########################
# Préparation d'un jeu de données avec aucune ligne
extracted_data[extracted_data.Id == -1].to_csv("data/no_data.csv", sep=';')

# Préparation d'un jeu de données avec aucune ligne manquante
extracted_data.loc[~extracted_data.review.isna(), :].to_csv("data/no_missing_values.csv", sep=';')

# Préparation d'un jeu de données sans la colonne review
extracted_data.drop("review", axis=1).to_csv("data/no_review_column.csv", sep=';')

########################## 3 ##########################
# Test sur aucune ligne dans le DataFrame
input_path = "data/no_data.csv"
output_path = "no_data_transform.csv"
extracted_data = extract(file_path=input_path, file_delimiter=';')
transformed_data = transform(data_frame=extracted_data)
load(data_frame=transformed_data, target_name=output_path)
load_data = extract(file_path=f"output/{output_path}", file_delimiter=';')
## Le pipeline s'est exécuté sans erreur
## S'assurer que le jeu de données existe et ne contient pas de lignes
load_data.shape


# Test sur le jeu de données avec aucune ligne manquante
input_path = "data/no_missing_values.csv"
output_path = "no_missing_values_transform.csv"
extracted_data = extract(file_path=input_path, file_delimiter=';')
transformed_data = transform(data_frame=extracted_data)
load(data_frame=transformed_data, target_name=output_path)
load_data = extract(file_path=f"output/{output_path}", file_delimiter=';')
## Le pipeline s'est exécuté sans erreur
## S'assurer que le nombre de lignes n'a pas bougé
print(f"Nombre de lignes initiales {extracted_data.shape[0]}")
print(f"Nombre de lignes dans le DataFrame chargé {load_data.shape[0]}")

# Test sur le jeu de données sans la colonne review
input_path = "data/no_review_column.csv"
output_path = "no_review_column_transform.csv"
extracted_data = extract(file_path=input_path, file_delimiter=';')
transformed_data = transform(data_frame=extracted_data)
load(data_frame=transformed_data, target_name=output_path)
load_data = extract(file_path=f"output/{output_path}", file_delimiter=';')
## Le pipeline lève une erreur.