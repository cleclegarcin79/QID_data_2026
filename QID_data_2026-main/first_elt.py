
import pandas as pd
import os
from sqlalchemy import create_engine, text

# Se placer dans le dossier du script Python
os.chdir(os.path.dirname(os.path.abspath(__file__)))

pd.set_option("display.max_columns", None)

# Création de l'engine SQLite
engine = create_engine("sqlite:///data_warehouse.sqlite")


# Extract
def extract(path, delimiter):

    df = pd.read_csv(path, delimiter=delimiter)

    print("Données extraites :")
    print(df.head())

    return df


# Load
def load(df, table_name):

    df.to_sql(
        table_name,
        con=engine,
        if_exists="replace",
        index=False
    )

    print("Table créée :", table_name)


# Transform
def transform(source_table, destination_table):

    with engine.begin() as connection:

        # Suppression de la table si elle existe
        query = text(f"DROP TABLE IF EXISTS {destination_table}")
        connection.execute(query)

        # Création de la table transformée
        query = text(f"""
            CREATE TABLE {destination_table} AS
            SELECT Id, review
            FROM {source_table}
            WHERE review IS NOT NULL
        """)

        connection.execute(query)

    print("Transformation réussie")


# Exécution du premier ELT
if __name__ == "__main__":

    # 1 - Extract
    df = extract("data/avis_film_fr_sample.csv", ";")

    # 2 - Load
    load(df, "avis_film_fr_sample")

    # 3.1.2 - Lecture avec read_sql_query
    df_sql = pd.read_sql_query(
        "SELECT * FROM avis_film_fr_sample",
        con=engine
    )

    print("Lecture avec read_sql_query :")
    print(df_sql.head())

    # 3.1.2 - Lecture avec read_sql_table
    df_table = pd.read_sql_table(
        "avis_film_fr_sample",
        con=engine
    )

    print("Lecture avec read_sql_table :")
    print(df_table.head())

    # 3.1.3 - Compter le nombre de lignes
    with engine.connect() as connection:

        query = text("SELECT COUNT(*) FROM avis_film_fr_sample")
        results = connection.execute(query).fetchall()

        print("Nombre de lignes :", results[0][0])

    # 3 - Transform
    transform(
        "avis_film_fr_sample",
        "avis_film_fr_sample_transform"
    )

    # Lecture de la table transformée
    df_transform = pd.read_sql_table(
        "avis_film_fr_sample_transform",
        con=engine
    )

    # Affichage des dimensions
    print("Dimension initiale :", df.shape)
    print("Dimension après transformation :", df_transform.shape)

    # Vérification du résultat
    print(df_transform.head())

    print("ELT terminé avec succès")
