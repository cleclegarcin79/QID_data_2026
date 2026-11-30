import pandas as pd
import os
from sqlalchemy import create_engine


#2.1.1 Mise en pratique (first_etl.py)

df = pd.read_csv("data/avis_film_fr_sample.csv", sep=";")

print(df.head(10))

#2.2.1 Mise en pratique (first_etl.py)

print("Dimension initiale :", df.shape)

df = df.loc[df["review"].notna()]

df = df.loc[:, ["Id", "review"]]

print("Dimension transformée :", df.shape)

#2.3.2 Mise en pratique (first_etl.py)

#1

def extract(filepath: str, delimiter: str = ";") -> pd.DataFrame:
    """Extrait les données d'un fichier CSV vers un DataFrame."""
    df = pd.read_csv(filepath, sep=delimiter)
    return df

#2

def transform(df: pd.DataFrame) -> pd.DataFrame:
    """Supprime les lignes sans commentaire et garde uniquement 'Id' et 'review'."""
    df_clean = df.loc[df["review"].notna(), ["Id", "review"]]
    return df_clean

#3

def load(df: pd.DataFrame, filename: str) -> None:
    """Crée le dossier 'output' si nécessaire et sauvegarde le DataFrame en CSV."""
    output_dir = "output"
    os.makedirs(output_dir, exist_ok=True)

    output_path = os.path.join(output_dir, filename)
    df.to_csv(output_path, sep=";", index=False)
    print(f"Fichier sauvegardé avec succès : {output_path}")


#4

#a
df_raw = extract("data/avis_film_fr_sample.csv", delimiter=";")

#b
df_transformed = transform(df_raw)

#c
load(df_transformed, "avis_film_fr_sample_transform.csv")


#3.1.2 Mise en pratique (first_elt.py)

#1

df_2 = pd.read_csv("data/avis_film_fr_sample.csv", sep=";")

engine = create_engine("sqlite:///data_warehouse.sqlite")

data_warehouse = engine.connect()

df_2.to_sql(
    name="avis_film_fr_sample",
    con=engine,
    if_exists="replace",
    index=False
)

#2

