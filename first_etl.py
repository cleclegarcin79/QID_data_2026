"""Partie 2 : premier ETL avec pandas."""
import os

import pandas as pd


def extract(chemin, delimiter=";"):
    return pd.read_csv(chemin, delimiter=delimiter)


def transform(df):
    # Lignes : commentaire présent. Colonnes : Id et review.
    return df.loc[df["review"].notna(), ["Id", "review"]]


def load(df, nom_fichier):
    os.makedirs("output", exist_ok=True)
    chemin = os.path.join("output", nom_fichier)
    df.to_csv(chemin, sep=";", index=False)
    return chemin


if __name__ == "__main__":
    df = extract("data/avis_film_fr_sample.csv")
    print(df.head())      # le fichier est bien chargé
    print(df.head(10))    # 10 premières lignes
    print("Dimension avant :", df.shape)

    df_transforme = transform(df)
    print("Dimension après :", df_transforme.shape)

    load(df_transforme, "avis_film_fr_sample_transform.csv")
