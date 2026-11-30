import logging
import pandas as pd


###configuration des logs
### force=True : basicConfig ne s'applique qu'une seule fois par defaut,
### force permet de reconfigurer (changer de niveau ou de fichier) dans le meme script
def configurer_logs(niveau, fichier=None):
    logging.basicConfig(
        format="%(levelname)s : %(message)s",
        level=niveau,
        filename=fichier,  # None = affichage dans le terminal
        force=True,
    )


###fonction extract : charger un fichier dans un DataFrame
### (question 2 : try/except si le fichier n'existe pas)
def extract(chemin, delimiter):
    try:
        df = pd.read_csv(chemin, sep=delimiter)
        logging.info(f"Fichier {chemin} charge")
        return df
    except FileNotFoundError:
        logging.error(f"Le fichier {chemin} n'existe pas")
        return None


###fonction transform : supprimer les lignes sans commentaire, garder Id et review
def transform(df):
    logging.debug(f"Dimension avant le filtre : {df.shape}")

    df = df.loc[df["review"].notna()]
    logging.info("Suppression des lignes sans commentaire")

    df = df.loc[:, ["Id", "review"]]
    logging.info("Selection des colonnes Id et review")

    logging.debug(f"Dimension apres le filtre : {df.shape}")
    return df


###question 3 (b) : pipeline de transformation tolerant a l'absence de la colonne Id
def pipeline_transform(df):
    try:
        df = transform(df)
        logging.info("Transformation realisee avec succes")
    except KeyError as e:
        if "Id" not in str(e):
            raise
        logging.warning("La colonne Id est absente des donnees : creation de la colonne")
        df.insert(0, "Id", range(len(df)))
        df = transform(df)
    return df


def exercices():
    ###question 1 : extract + transform sur le fichier sample
    df = extract("data/avis_film_fr_sample.csv", ";")
    df = transform(df)

    ###question 2 : fichier qui n'existe pas -> log d'erreur
    extract("data/avis_film_en_sample.csv", ";")

    ###question 3 (a) : creation d'un fichier sans la colonne Id
    df = pd.read_csv("data/avis_film_fr_sample.csv", sep=";")
    df = df.drop(columns=["Id"])
    df.to_csv("data/avis_film_fr_sample_without_id.csv", sep=";", index=False)

    ###question 3 (c) : application du pipeline au fichier sans Id
    df = extract("data/avis_film_fr_sample_without_id.csv", ";")
    df = pipeline_transform(df)
    print(df.head())


if __name__ == "__main__":
    ###question 1 (a)(b) : niveau DEBUG -> debug, info, warning et error s'affichent
    print("===== Niveau DEBUG =====")
    configurer_logs(logging.DEBUG)
    exercices()

    ###question 1 (c) : niveau INFO -> les logs de debug (dimensions) disparaissent
    print("===== Niveau INFO =====")
    configurer_logs(logging.INFO)
    exercices()

    ###question 4 : ecriture des logs dans le fichier monitoring_pipeline.log
    configurer_logs(logging.DEBUG, "monitoring_pipeline.log")
    exercices()
