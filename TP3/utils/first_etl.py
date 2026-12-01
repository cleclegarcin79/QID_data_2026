""" # Ancienne version partie 1

import os
import pandas as pd


def extract(file_path: str, file_delimiter: str):
    return pd.read_csv(filepath_or_buffer=file_path, delimiter=file_delimiter)


def transform(data_frame: pd.DataFrame):
    return data_frame.loc[~data_frame.review.isna(), ['Id', 'review']]


def load(data_frame: pd.DataFrame, target_name: str):
    os.makedirs("output", exist_ok=True)
    return data_frame.to_csv(f"output/{target_name}", sep=';', index=False) """

# Version partie 3

import logging
import os

import pandas as pd

BASE_DIR = "/workspaces/QID_data_2026"
OUTPUT_DIR = os.path.join(BASE_DIR, "output")


def extract(file_path: str, file_delimiter: str = ";") -> pd.DataFrame:
    return pd.read_csv(filepath_or_buffer=file_path, delimiter=file_delimiter)


def transform(data_frame: pd.DataFrame) -> pd.DataFrame:
    return data_frame.loc[data_frame["review"].notna(), ["Id", "review"]]


def load(data_frame: pd.DataFrame, target_name: str) -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    data_frame.to_csv(os.path.join(OUTPUT_DIR, target_name), sep=";", index=False)


def etl_pipeline(file_path: str, target_name: str) -> None:
    """Enchaîne les trois étapes de l'ETL, avec des logs entre chaque étape."""
    logging.info(f"Extraction du fichier {file_path}")
    df = extract(file_path, ";")
    logging.info(f"Extraction terminée : {df.shape}")

    logging.info("Transformation des données")
    df = transform(df)
    logging.info(f"Transformation terminée : {df.shape}")

    logging.info(f"Chargement dans {OUTPUT_DIR}/{target_name}")
    load(df, target_name)
    logging.info("Chargement terminé")