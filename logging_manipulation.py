"""
TD2 - Partie 5 : monitorer le pipeline avec le package logging
"""
import logging

import pandas as pd

FORMAT = "%(levelname)s : %(message)s"
SAMPLE = "data/avis_film_fr_sample.csv"
SAMPLE_WITHOUT_ID = "data/avis_film_fr_sample_without_id.csv"
LOG_FILE = "monitoring_pipeline.log"


# ------------------------------------------------------------------
# Fonctions reprises de first_etl.py, avec des logs
# ------------------------------------------------------------------
def extract(file_path, delimiter):
    """Charge un CSV. Si le fichier n'existe pas, log d'erreur et renvoie None."""
    try:
        df = pd.read_csv(file_path, delimiter=delimiter)
        logging.info(f"Fichier '{file_path}' chargé")
        return df
    except FileNotFoundError:
        logging.error(f"Le fichier '{file_path}' n'existe pas : extraction impossible")
        return None


def transform(df):
    """Supprime les lignes sans commentaire et garde les colonnes 'Id' et 'review'."""
    logging.debug(f"Dimension avant transformation : {df.shape}")

    logging.info("Suppression des lignes qui ne contiennent pas de commentaire")
    df = df.loc[df["review"].notna(), :]

    logging.info("Conservation des colonnes 'Id' et 'review' uniquement")
    df = df.loc[:, ["Id", "review"]]

    logging.debug(f"Dimension après transformation : {df.shape}")
    return df.reset_index(drop=True)


def transform_avec_controle_id(df):
    """Applique transform. Si la colonne 'Id' manque, log d'avertissement,
    création de la colonne à la volée, puis nouvelle tentative."""
    try:
        df_transform = transform(df)
        logging.info("Transformation réalisée sans problème")
    except KeyError as erreur:
        if "Id" not in str(erreur):
            raise  # une autre colonne manque : ce n'est pas le cas prévu, on laisse l'erreur remonter
        logging.warning("La colonne 'Id' est absente des données : création de la colonne à la volée")
        df = df.copy()
        df.insert(0, "Id", range(len(df)))   # Id = 0, 1, 2... comme dans le fichier d'origine
        df_transform = transform(df)
        logging.info("Transformation réalisée après création de la colonne 'Id'")
    return df_transform


def configurer_logs(level, filename=None):
    """basicConfig ne s'applique qu'une fois par exécution :
    force=True permet de changer la configuration en cours de script."""
    if filename:
        logging.basicConfig(filename=filename, encoding="utf-8", level=level, force=True,
                            format="%(asctime)s - " + FORMAT)
    else:
        logging.basicConfig(format=FORMAT, level=level, force=True)


def executer_exercices():
    # 1.(b) extract + transform sur le fichier d'exemple
    df = extract(SAMPLE, ";")
    transform(df)

    # 2.(a) fichier qui n'existe pas -> log d'erreur
    extract("data/avis_film_en_sample.csv", ";")

    # 3.(b) fichier normal -> log d'information "tout s'est bien passé"
    transform_avec_controle_id(df)

    # 3.(c) fichier sans colonne Id -> log d'avertissement puis création de la colonne
    df_sans_id = extract(SAMPLE_WITHOUT_ID, ";")
    resultat = transform_avec_controle_id(df_sans_id)
    logging.debug(f"Résultat sur le fichier sans Id : {resultat.shape}")


if __name__ == "__main__":

    # 3.(a) Préparer le fichier sans colonne Id
    df = pd.read_csv(SAMPLE, delimiter=";")
    df.drop(columns="Id").to_csv(SAMPLE_WITHOUT_ID, sep=";", index=False)

    # 1.(a) Logs au niveau DEBUG : les 4 niveaux s'affichent
    print("========== Logs au niveau DEBUG ==========", flush=True)
    configurer_logs(logging.DEBUG)
    executer_exercices()

    # 1.(c) Logs au niveau INFO : les logs DEBUG (dimensions) n'apparaissent plus
    print("\n========== Logs au niveau INFO ==========", flush=True)
    configurer_logs(logging.INFO)
    executer_exercices()

    # 4. Écrire les logs dans le fichier monitoring_pipeline.log (avec la date et l'heure)
    configurer_logs(logging.DEBUG, filename=LOG_FILE)
    executer_exercices()
    logging.shutdown()
    print(f"\nLes logs de la dernière exécution ont été écrits dans '{LOG_FILE}'")
