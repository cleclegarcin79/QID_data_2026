# TD2 - Partie 5 : logging
import logging
import pandas as pd

# 1.(a) niveau DEBUG -> les 4 niveaux s'affichent
# 1.(c) remplacer DEBUG par INFO : les logs de debug disparaissent
# 4.    ajouter filename="monitoring_pipeline.log" pour écrire dans un fichier
logging.basicConfig(format="%(asctime)s %(levelname)s : %(message)s",
                    level=logging.DEBUG,
                    # filename="monitoring_pipeline.log",
                    )


def extract(chemin, delimiter=None):
    # 2. try/except sur l'existence du fichier
    try:
        if delimiter is None:
            df = pd.read_csv(chemin, sep=None, engine="python")
        else:
            df = pd.read_csv(chemin, sep=delimiter)
        logging.info(f"Fichier {chemin} chargé")
        return df
    except FileNotFoundError:
        logging.error(f"Le fichier {chemin} n'existe pas")
        return None


def transform(df):
    logging.debug(f"Dimension avant transformation : {df.shape}")
    df = df.loc[df["review"].notna(), :]
    logging.info("Lignes sans commentaire supprimées")
    df = df.loc[:, ["Id", "review"]]
    logging.info("Colonnes Id et review conservées")
    logging.debug(f"Dimension après transformation : {df.shape}")
    return df


def pipeline(chemin):
    """3.(b) : transform avec gestion de l'absence de la colonne Id."""
    df = extract(chemin)
    if df is None:
        return None
    try:
        resultat = transform(df)
        logging.info("Transformation réussie")
    except KeyError:
        logging.warning("Colonne Id absente : création de la colonne à la volée")
        df["Id"] = range(1, len(df) + 1)
        resultat = transform(df)
    return resultat


if __name__ == "__main__":
    # 1.(b)
    transform(extract("data/avis_film_fr_sample.csv"))

    # 2.(a) fichier inexistant -> log ERROR
    extract("data/avis_film_en_sample.csv")

    # 3.(a) créer un fichier sans la colonne Id
    df = pd.read_csv("data/avis_film_fr_sample.csv", sep=None, engine="python")
    df.drop(columns=["Id"]).to_csv("data/avis_film_fr_sample_without_id.csv", index=False)

    # 3.(c) appliquer le pipeline -> log WARNING puis transformation
    print(pipeline("data/avis_film_fr_sample_without_id.csv").head())
