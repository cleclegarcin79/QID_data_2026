import logging
import pandas as pd

# Pour l'étape 4 : ajouter filename="monitoring_pipeline.log"
logging.basicConfig(format="%(levelname)s: %(message)s", level=logging.DEBUG)


def extract(path, delimiter=";"):
    try:
        return pd.read_csv(path, delimiter=delimiter)
    except FileNotFoundError:
        logging.error(f"Fichier introuvable : {path}")
        raise


def transform(df):
    logging.debug(f"Dimension avant filtre : {df.shape}")
    logging.info("Suppression des lignes sans commentaire")
    df = df.loc[df["review"].notna(), :]
    logging.info("Sélection des colonnes Id et review")
    df = df.loc[:, ["Id", "review"]]
    logging.debug(f"Dimension après filtre : {df.shape}")
    return df


def run(path):
    df = extract(path)
    try:
        df_t = transform(df)
        logging.info("Transformation réussie")
    except KeyError:
        logging.warning("Colonne 'Id' absente : création à la volée")
        df["Id"] = range(len(df))
        df_t = transform(df)
        logging.info("Transformation réussie après création de Id")
    return df_t


if __name__ == "__main__":
    # 1. extract + transform (changer level en INFO pour comparer)
    run("data/avis_film_fr_sample.csv")

    # 2. fichier inexistant
    try:
        run("data/avis_film_en_sample.csv")
    except FileNotFoundError:
        pass

    # 3. fichier sans colonne Id
    df = pd.read_csv("data/avis_film_fr_sample.csv", delimiter=";").drop(columns="Id")
    df.to_csv("data/avis_film_fr_sample_without_id.csv", sep=";", index=False)
    run("data/avis_film_fr_sample_without_id.csv")
