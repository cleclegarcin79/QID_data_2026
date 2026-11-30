import csv 
import pandas as pd


#partie extract
df = pd.read_csv("data/avis_film_fr_sample.csv", sep=";")

print(df.head(10))




#partie transform

# Afficher la dimension initiale
print("dimension initiale",df.shape)

# Supprimer les lignes sans commentaire
df = df.loc[df["review"].notna(), :]

# Garder uniquement les colonnes Id et review
df = df.loc[:, ["Id", "review"]]

# Afficher la dimension finale
print("dimension finale",df.shape)

#partie Load

import os

#crée le dossier output
#exist_ok=true évite une erreur si le dossier existe déjà

os.makedirs("output", exist_ok=True)

df.to_csv("output/avis_film_fr_sample_transform.csv", sep=";", index=False)

#2.3.2 création de l'ETL

# 1. Extract
def extract(chemin, delimiter):
    return pd.read_csv(chemin, sep=delimiter)

# 2. Transform
def transform(df):
    df = df.loc[df["review"].notna(), :]
    df = df.loc[:, ["Id", "review"]]
    return df

# 3. Load
def load(df, nom_fichier):
    os.makedirs("output", exist_ok=True)
    df.to_csv("output/" + nom_fichier, sep=";", index=False)

# 4. Exécution de l'ETL
df = extract("data/avis_film_fr_sample.csv", ";")
df = transform(df)
load(df, "avis_film_fr_sample_transform.csv")
