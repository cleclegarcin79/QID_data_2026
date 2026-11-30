import pandas as pd
import os
import sqlalchemy
from pandas import read_sql_query
from sqlalchemy import create_engine

# PARTIE 2 - TD

#importation data frame
df = pd.read_csv("data/avis_film_fr_sample.csv", sep=";")

#lecture des 5 premieres lignes
#print(df.head())
#affichage du nombre de ligne et de cologne
#print(df.shape)

#suppression des lignes de review vide
#df = df.loc[df["review"].notna()]
#conservation des colonnes Id et review
#df = df.loc[:, ["Id","review"]]
#print(df.shape)
#creation folder
#os.makedirs("output", exist_ok=True)
#creation csv
#df.to_csv("output/avis_film_fr_sample.csv", sep=";", index=False)

def extract(chemin_fichier, delimiter=";"):
    df = pd.read_csv(chemin_fichier, sep=delimiter)
    return df

#df = extract("output/avis_film_fr_sample.csv")
#print(df.head)

def transform(df):
    df = df.loc[df["review"].notna(), ["Id", "review"]]
    return df.reset_index(drop=True)
#df = transform(df)
#print(df.head)

def load (chemin_folder, df):
    os.makedirs(chemin_folder, exist_ok=True)
    chemin_fichier = os.path.join(chemin_folder, "avis_film_fr_sample_transform.csv")
    df.to_csv(chemin_fichier, sep=";", index=False)

#appel des 3 fonctions extract, transform, load
#df = extract("data/avis_film_fr_sample.csv")
#df = transform(df)
#load("output", df)

#PARTIE 3 - TD

engine = create_engine("sqlite:///data_warehouse.sqlite")
df.to_sql("avis_film_fr_sample", con=engine, if_exists="replace", index=False)

#df = pd.read_sql_query("SELECT * FROM avis_film_fr_sample", con=engine)
df = pd.read_sql_table("avis_film_fr_sample", con=engine)
print(df.head())

#+++++====+++