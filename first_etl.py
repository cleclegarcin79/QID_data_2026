import pandas as pd
import os
import csv

data = pd.read_csv("data/avis_film_fr_sample.csv", sep = ";")
print(data.head(10))

# Dimension du dataframe
print(data.shape)

# Suppression des lignes qui ne contiennent pas de commentaires
data_modif = data.loc[~data["review"].isnull()]
print(data_modif.shape)

# On ne conserve que les colonnes Id et review
data_reduced = data_modif.loc[:, ['Id', 'review']]
print(data_reduced.shape)

# Sauvergarde du fichier dans le répertoire dédié
os.makedirs("output", exist_ok=True)
data_reduced.to_csv("output/data_transforme.csv",  index=False, sep=";")

# Construction extract
def extract(chemin, sep):
     return pd.read_csv(chemin, sep=sep)

# Construction fonction transform
def transform(data):
    if 'review' in data.columns:
        data = data.loc[~data["review"].isnull()]
    if 'Id' in data.columns : 
        return data.loc[:, ['Id', 'review']]

# Construction de la fonction 
# Fonction load
def load(fichier):
    nom_fichier = input("Entrez le nom du fichier de sortie: ")
    fichier.to_csv(f"output/{nom_fichier}_transforme.csv",  index=False, sep=";")
    print("Votre fichier a bien été crée dans le répertoire output")

# Test
test = extract("data/avis_film_fr_sample.csv", sep = ";")
test_transforme = transform(test)
load(test_transforme)


