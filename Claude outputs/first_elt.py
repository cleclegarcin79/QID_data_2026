"""
TD2 - Partie 3 : construire son premier ELT avec Python (pandas + SQLAlchemy + SQLite)
"""
import pandas as pd
from sqlalchemy import create_engine, inspect, text

# Base SQLite : un simple fichier, créé automatiquement s'il n'existe pas
engine = create_engine("sqlite:///data_warehouse.sqlite")


# ------------------------------------------------------------------
# 3.1.4 - Les trois fonctions de l'ELT
# ------------------------------------------------------------------
def extract(file_path, delimiter):
    """Charge un fichier CSV dans un DataFrame."""
    return pd.read_csv(file_path, delimiter=delimiter)


def load(df, table_name):
    """Crée la table dans la base (remplace les données si la table existe déjà)."""
    df.to_sql(table_name, engine, if_exists="replace", index=False)


def transform(source_table, destination_table):
    """Supprime les lignes sans commentaire, garde 'Id' et 'review',
    et écrit le résultat dans la table de destination (tout se fait en SQL)."""
    # engine.begin() ouvre une transaction et la valide (commit) automatiquement
    with engine.begin() as connection:
        connection.execute(text(f"DROP TABLE IF EXISTS {destination_table}"))
        connection.execute(text(
            f"CREATE TABLE {destination_table} AS "
            f"SELECT Id, review FROM {source_table} "
            f"WHERE review IS NOT NULL"
        ))


# Ce bloc ne s'exécute que si on lance ce fichier directement
if __name__ == "__main__":

    # --------------------------------------------------------------
    # 3.1.2 - Mise en pratique
    # --------------------------------------------------------------
    # (a) Lire le fichier CSV du répertoire data
    df = pd.read_csv("data/avis_film_fr_sample.csv", delimiter=";")

    # (a) L'engine sqlite "data_warehouse.sqlite" est créé en haut du fichier
    # (a) Créer la table 'avis_film_fr_sample' avec to_sql()
    df.to_sql("avis_film_fr_sample", engine, if_exists="replace", index=False)

    # Lister les tables de la base
    # (engine.table_names() du sujet n'existe plus depuis SQLAlchemy 2.0 -> inspect)
    print("Tables de la base :", inspect(engine).get_table_names())

    # 2. Lire la table avec read_sql_query
    df_query = pd.read_sql_query("SELECT * FROM avis_film_fr_sample", engine)
    print("\n=== read_sql_query ===")
    print(df_query.head())
    print("Dimension :", df_query.shape)

    # (a) Même chose avec read_sql_table
    df_table = pd.read_sql_table("avis_film_fr_sample", engine)
    print("\n=== read_sql_table ===")
    print(df_table.head())
    print("Dimension :", df_table.shape)

    # Exécuter une requête SQL avec SQLAlchemy : les 5 premières lignes
    with engine.connect() as connection:
        query = text("SELECT * FROM avis_film_fr_sample LIMIT 5")
        results = connection.execute(query).fetchall()
    print("\n=== 5 premières lignes via SQLAlchemy ===")
    for row in results:
        print(row)

    # --------------------------------------------------------------
    # 3.1.3 - Compter le nombre de lignes de la table
    # --------------------------------------------------------------
    with engine.connect() as connection:
        nb_lignes = connection.execute(
            text("SELECT COUNT(*) FROM avis_film_fr_sample")
        ).scalar()
    print("\nNombre de lignes dans 'avis_film_fr_sample' :", nb_lignes)

    # --------------------------------------------------------------
    # 3.1.4 - Exécution de notre premier ELT
    # --------------------------------------------------------------
    print("\n=== Premier ELT ===")
    data = extract("data/avis_film_fr_sample.csv", ";")                   # Extract
    load(data, "avis_film_fr_sample")                                      # Load
    transform("avis_film_fr_sample", "avis_film_fr_sample_transform")      # Transform

    # Dimension de la table transformée pour vérifier que tout est bon
    df_transform = pd.read_sql_table("avis_film_fr_sample_transform", engine)
    print("Dimension de la table transformée :", df_transform.shape)
    print(df_transform.head())
