"""
TD2 - Partie 2 : construire son premier ETL avec Python (pandas)
"""
import os

import pandas as pd

OUTPUT_DIR = "output"


# ------------------------------------------------------------------
# 2.3.2 - Les trois fonctions de l'ETL
# (définies en haut du fichier pour pouvoir être importées plus tard
#  dans logging_manipulation.py, assertion.py et test_etl.py)
# ------------------------------------------------------------------
def extract(file_path, delimiter):
    """Charge un fichier CSV dans un DataFrame."""
    return pd.read_csv(file_path, delimiter=delimiter)


def transform(df):
    """Supprime les lignes sans commentaire et garde les colonnes 'Id' et 'review'."""
    df = df.loc[df["review"].notna(), :]   # lignes : seulement celles avec un commentaire
    df = df.loc[:, ["Id", "review"]]       # colonnes : seulement Id et review
    # On renumérote l'index (0, 1, 2...) pour qu'il soit identique à celui
    # du fichier relu après le load (utile pour equals() dans la partie 6).
    return df.reset_index(drop=True)


def load(df, file_name):
    """Écrit le DataFrame en CSV (séparateur ';', sans index) dans le dossier output."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)  # crée le dossier s'il n'existe pas
    df.to_csv(os.path.join(OUTPUT_DIR, file_name), sep=";", index=False)


# Ce bloc ne s'exécute que si on lance ce fichier directement,
# pas quand un autre script fait "from first_etl import extract, transform".
if __name__ == "__main__":

    # --------------------------------------------------------------
    # 2.1.1 - E de ETL : Extract
    # --------------------------------------------------------------
    df = pd.read_csv("data/avis_film_fr_sample.csv", delimiter=";")

    print("=== Vérification du chargement (5 premières lignes) ===")
    print(df.head())

    print("\n=== 10 premières lignes ===")
    print(df.head(10))

    # --------------------------------------------------------------
    # 2.2.1 - T de ETL : Transform
    # --------------------------------------------------------------
    print("\nDimension du DataFrame :", df.shape)

    # Supprimer les lignes qui ne contiennent pas de commentaire
    df_transform = df.loc[df["review"].notna(), :]

    # Garder uniquement les colonnes 'Id' et 'review'
    df_transform = df_transform.loc[:, ["Id", "review"]]

    print("Dimension du DataFrame transformé :", df_transform.shape)

    # --------------------------------------------------------------
    # 2.3.1 - L de ETL : Load
    # --------------------------------------------------------------
    if not os.path.exists("output"):
        os.makedirs("output")

    df_transform.to_csv("output/avis_film_fr_sample_transform.csv", sep=";", index=False)
    print("\nFichier écrit : output/avis_film_fr_sample_transform.csv")

    # --------------------------------------------------------------
    # 2.3.2 - Exécution de notre premier ETL avec les fonctions
    # --------------------------------------------------------------
    print("\n=== Premier ETL ===")
    data = extract("data/avis_film_fr_sample.csv", ";")                # (a) Extract
    data_transform = transform(data)                                    # (b) Transform
    load(data_transform, "avis_film_fr_sample_transform.csv")           # (c) Load
    print("ETL terminé :", data_transform.shape, "-> output/avis_film_fr_sample_transform.csv")
