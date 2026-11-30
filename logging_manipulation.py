"""Partie 5 : logging.

Usage : python logging_manipulation.py [DEBUG|INFO] [fichier_de_log]
"""
import logging
import sys

import pandas as pd


def extract(chemin, delimiter=";"):
    try:
        df = pd.read_csv(chemin, delimiter=delimiter)
    except FileNotFoundError:
        logging.error("Fichier introuvable : %s", chemin)
        raise
    logging.info("Fichier chargé : %s", chemin)
    return df


def transform(df):
    logging.debug("Dimension avant filtre : %s", df.shape)
    logging.info("Suppression des lignes sans commentaire")
    logging.info("Sélection des colonnes Id et review")
    resultat = df.loc[df["review"].notna(), ["Id", "review"]]
    logging.debug("Dimension après filtre : %s", resultat.shape)
    return resultat


def transform_avec_reprise(df):
    try:
        resultat = transform(df)
    except KeyError as erreur:
        # Seule l'absence de Id est tolérée
        if "Id" in df.columns or "review" not in df.columns:
            logging.error("Colonne manquante : %s", erreur)
            raise
        logging.warning("Colonne Id absente : création à la volée")
        resultat = transform(df.assign(Id=range(1, len(df) + 1)))
    logging.info("Transformation réussie")
    return resultat


if __name__ == "__main__":
    logging.basicConfig(
        format="%(levelname)s: %(message)s",
        level=sys.argv[1] if len(sys.argv) > 1 else "DEBUG",
        filename=sys.argv[2] if len(sys.argv) > 2 else None,
        encoding="utf-8",
    )

    df = extract("data/avis_film_fr_sample.csv")
    transform(df)

    try:
        extract("data/avis_film_en_sample.csv")
    except FileNotFoundError:
        pass  # erreur déjà loguée : on continue la démonstration

    sans_id = "data/avis_film_fr_sample_without_id.csv"
    df.drop(columns="Id").to_csv(sans_id, sep=";", index=False)
    transform_avec_reprise(extract(sans_id))
