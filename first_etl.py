# TD2 - Partie 2 : premier ETL (Extract, Transform, Load)
import os
import pandas as pd

FICHIER = "data/avis_film_fr_sample.csv"


# ---------- 2.1 / 2.2 / 2.3 : pas à pas ----------
def pas_a_pas():
    # 2.1 Extract
    df = pd.read_csv(FICHIER, sep=None, engine="python")  # sep=None : pandas devine le séparateur
    print(df.head())          # vérifier que le fichier est bien chargé
    print(df.head(10))        # 10 premières lignes
    print(df.columns.tolist())

    # 2.2 Transform
    print("Dimension avant :", df.shape)
    df = df.loc[df["review"].notna(), :]      # supprimer les lignes sans commentaire
    df = df.loc[:, ["Id", "review"]]          # garder Id et review
    print("Dimension après :", df.shape)

    # 2.3 Load
    os.makedirs("output", exist_ok=True)      # crée le dossier s'il n'existe pas
    df.to_csv("output/avis_film_fr_sample_pas_a_pas.csv", sep=";", index=False)


# ---------- 2.3.2 : le même ETL en fonctions ----------
def extract(chemin, delimiter=None):
    """Charge un fichier CSV dans un DataFrame (delimiter=None : détection automatique)."""
    if delimiter is None:
        return pd.read_csv(chemin, sep=None, engine="python")
    return pd.read_csv(chemin, sep=delimiter)


def transform(df):
    """Supprime les lignes sans commentaire et garde les colonnes Id et review."""
    return df.loc[df["review"].notna(), ["Id", "review"]]


def load(df, nom_fichier):
    """Écrit le DataFrame en CSV (séparateur ';', sans index) dans le dossier output."""
    os.makedirs("output", exist_ok=True)
    df.to_csv(os.path.join("output", nom_fichier), sep=";", index=False)


if __name__ == "__main__":
    pas_a_pas()

    donnees = extract(FICHIER)
    donnees_transformees = transform(donnees)
    load(donnees_transformees, "avis_film_fr_sample_transform.csv")
    print("ETL terminé :", donnees_transformees.shape)
