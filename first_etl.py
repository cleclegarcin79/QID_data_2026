import os
import pandas as pd
from sqlalchemy import create_engine

file = pd.read_csv("data/avis_film_fr_sample.csv", sep=";")
pd.set_option("display.max_columns",None)
print(file.head(10))


###dimension du dataframe
print(file.shape)


###suppression des lignes sans commentaire
file = file.loc[file["review"].notna()]
print(file.head(10))
print(file.shape)

###garder les colonnes id et rewiew
file = file.loc[:, ["Id", "review"]]
print(file.head(10))
print(file.shape)

###ecrire dans un repertoire nommer output
if not os.path.exists("output"):
    os.makedirs("output")
file.to_csv("output/avis_film_fr_sample.csv", sep=";", index=False)


###fonction extract : charger un fichier dans un DataFrame
def extract(chemin, delimiter):
    df = pd.read_csv(chemin, sep=delimiter)
    return df


###fonction transform : appliquer le filtre realise precedemment
def transform(df):
    df = df.loc[df["review"].notna()]
    df = df.loc[:, ["Id", "review"]]
    return df


###fonction load : ecrire un DataFrame en csv dans le dossier output
def load(df, nom_fichier):
    if not os.path.exists("output"):
        os.makedirs("output")
    df.to_csv(os.path.join("output", nom_fichier), sep=";", index=False)


###execution de notre premier ETL
df = extract("data/avis_film_fr_sample.csv", ";")
df = transform(df)
load(df, "avis_film_fr_sample_transform.csv")
print(df.shape)

##part 3 
