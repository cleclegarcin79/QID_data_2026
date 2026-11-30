
import pandas as pd
import os
import logging

# Se placer dans le dossier du script Python
os.chdir(os.path.dirname(os.path.abspath(__file__)))

pd.set_option("display.max_columns", None)


# Configuration des logs
logging.basicConfig(
    filename="monitoring_pipeline.log",
    format="%(levelname)s: %(message)s",
    level=logging.DEBUG,
    encoding="utf-8"
)


# Question 1 et 2 - Extract
def extract(path, delimiter):

    try:
        df = pd.read_csv(path, delimiter=delimiter)

        logging.info(f"Extraction réussie : {path}")

        return df

    except FileNotFoundError:

        logging.error(f"Le fichier {path} n'existe pas")

        return None


# Question 1 - Transform
def transform(df):

    logging.debug(f"Dimension initiale : {df.shape}")

    # Supprimer les lignes sans commentaire
    logging.info("Suppression des lignes sans commentaire")

    df = df.loc[df["review"].notna(), :]

    # Garder uniquement Id et review
    logging.info("Sélection des colonnes Id et review")

    df = df.loc[:, ["Id", "review"]]

    logging.debug(f"Dimension après transformation : {df.shape}")

    return df


# Question 3.b - Pipeline
def pipeline(path, delimiter):

    df = extract(path, delimiter)

    if df is None:
        return None

    try:
        df_transform = transform(df)

    except KeyError:

        if "Id" not in df.columns and "review" in df.columns:

            logging.warning("La colonne Id est absente")

            # Création automatique de la colonne Id
            df["Id"] = range(1, len(df) + 1)

            logging.info("Création automatique de la colonne Id")

            # Relancer la transformation
            df_transform = transform(df)

        else:
            logging.error("Une autre colonne nécessaire est absente")
            raise

    logging.info("Transformation réussie")

    return df_transform


# Exécution du programme
if __name__ == "__main__":

    # Question 1 - Fichier normal
    logging.info("--- TEST 1 : Fichier normal ---")

    df_transform = pipeline(
        "data/avis_film_fr_sample.csv",
        ";"
    )


    # Question 2 - Fichier inexistant
    logging.info("--- TEST 2 : Fichier inexistant ---")

    pipeline(
        "data/avis_film_en_sample.csv",
        ";"
    )


    # Question 3.a - Création du fichier sans Id
    logging.info("--- Création du fichier sans Id ---")

    df = pd.read_csv(
        "data/avis_film_fr_sample.csv",
        delimiter=";"
    )

    df = df.drop(columns=["Id"])

    df.to_csv(
        "data/avis_film_fr_sample_without_id.csv",
        sep=";",
        index=False
    )

    logging.info("Fichier sans Id créé")


    # Question 3.c - Test du fichier sans Id
    logging.info("--- TEST 3 : Fichier sans Id ---")

    df_transform = pipeline(
        "data/avis_film_fr_sample_without_id.csv",
        ";"
    )

    print(df_transform.head())


    # Question 4 - Fin du programme
    logging.info("--- Fin du programme ---")

    print("Programme terminé")
    print("Consultez le fichier monitoring_pipeline.log")
