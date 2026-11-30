# TD2 - Partie 3 : premier ELT avec SQLAlchemy + SQLite
# Installer avant : pip install sqlalchemy
import pandas as pd
from sqlalchemy import create_engine, inspect, text

FICHIER = "data/avis_film_fr_sample.csv"
engine = create_engine("sqlite:///data_warehouse.sqlite")


def pas_a_pas():
    # 3.1.2 - 1. Lire le CSV, créer la base et la table
    df = pd.read_csv(FICHIER, sep=None, engine="python")
    df.to_sql("avis_film_fr_sample", engine, if_exists="replace", index=False)
    # (table_names() n'existe plus dans SQLAlchemy 2 : on utilise inspect)
    print("Tables :", inspect(engine).get_table_names())

    # 3.1.2 - 2. Relire la table
    df1 = pd.read_sql_query("SELECT * FROM avis_film_fr_sample", engine)
    print(df1.head(), df1.shape)
    df2 = pd.read_sql_table("avis_film_fr_sample", engine)        # (a)
    print(df2.head(), df2.shape)

    # 3.1.3 Compter le nombre de lignes
    with engine.connect() as connection:
        nb = connection.execute(text("SELECT COUNT(*) FROM avis_film_fr_sample")).scalar()
    print("Nombre de lignes :", nb)


# ---------- 3.1.4 : l'ELT en fonctions ----------
def extract(chemin, delimiter=None):
    if delimiter is None:
        return pd.read_csv(chemin, sep=None, engine="python")
    return pd.read_csv(chemin, sep=delimiter)


def load(df, nom_table):
    """Crée la table (remplace les données si elle existe déjà)."""
    df.to_sql(nom_table, engine, if_exists="replace", index=False)


def transform(table_source, table_destination):
    """Transformation faite DANS la base, en SQL (c'est ce qui fait un ELT)."""
    with engine.begin() as connection:   # begin() : valide (commit) automatiquement
        connection.execute(text(f"DROP TABLE IF EXISTS {table_destination}"))
        connection.execute(text(
            f"CREATE TABLE {table_destination} AS "
            f"SELECT Id, review FROM {table_source} "
            f"WHERE review IS NOT NULL AND TRIM(review) <> ''"
        ))


if __name__ == "__main__":
    pas_a_pas()

    donnees = extract(FICHIER)                                   # E
    load(donnees, "avis_film_fr_sample")                         # L
    transform("avis_film_fr_sample", "avis_film_fr_sample_transform")  # T
    resultat = pd.read_sql_table("avis_film_fr_sample_transform", engine)
    print("Dimension de la table transformée :", resultat.shape)
