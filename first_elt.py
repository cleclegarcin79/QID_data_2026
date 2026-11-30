"""Partie 3 : premier ELT avec SQLAlchemy et SQLite. Installation : pip install SQLAlchemy"""
import pandas as pd
from sqlalchemy import create_engine, inspect, text

engine = create_engine("sqlite:///data_warehouse.sqlite")


def extract(chemin, delimiter=";"):
    return pd.read_csv(chemin, delimiter=delimiter)


def load(df, table):
    df.to_sql(table, engine, if_exists="replace", index=False)


def transform(table_source, table_destination):
    # Les noms de tables viennent du code, jamais d'une saisie utilisateur.
    # engine.begin() valide (commit) automatiquement à la sortie du bloc.
    with engine.begin() as connection:
        connection.execute(text(f'DROP TABLE IF EXISTS "{table_destination}"'))
        connection.execute(text(
            f'CREATE TABLE "{table_destination}" AS '
            f'SELECT "Id", "review" FROM "{table_source}" '
            f'WHERE "review" IS NOT NULL'
        ))


if __name__ == "__main__":
    table = "avis_film_fr_sample"
    table_transform = "avis_film_fr_sample_transform"

    # E puis L
    load(extract("data/avis_film_fr_sample.csv"), table)
    print(inspect(engine).get_table_names())

    # Lecture de la table, des deux façons
    print(pd.read_sql_query(f"SELECT * FROM {table}", engine).head())
    print(pd.read_sql_table(table, engine).head())

    with engine.connect() as connection:
        print(connection.execute(text(f"SELECT * FROM {table} LIMIT 5")).fetchall())
        print("Nombre de lignes :",
              connection.execute(text(f"SELECT COUNT(*) FROM {table}")).scalar())

    # T, directement dans la base
    transform(table, table_transform)
    print("Dimension transformée :", pd.read_sql_table(table_transform, engine).shape)
