import pandas as pd
from sqlalchemy import create_engine, text

engine = create_engine("sqlite:///data_warehouse.sqlite")


def extract(path, delimiter=";"):
    return pd.read_csv(path, delimiter=delimiter)


def load(df, table_name):
    """Crée la table (remplace si elle existe déjà)."""
    df.to_sql(table_name, engine, if_exists="replace", index=False)


def transform(source, destination):
    """T en SQL : lignes avec commentaire, colonnes Id et review."""
    with engine.begin() as conn:
        conn.execute(text(f"DROP TABLE IF EXISTS {destination}"))
        conn.execute(text(
            f"CREATE TABLE {destination} AS "
            f"SELECT Id, review FROM {source} WHERE review IS NOT NULL"
        ))


if __name__ == "__main__":
    df = extract("data/avis_film_fr_sample.csv")
    load(df, "avis_film_fr_sample")

    # Lecture avec pandas
    print(pd.read_sql_query("SELECT * FROM avis_film_fr_sample", engine).head())
    print(pd.read_sql_table("avis_film_fr_sample", engine).head())

    # Nombre de lignes
    with engine.connect() as conn:
        n = conn.execute(text("SELECT COUNT(*) FROM avis_film_fr_sample")).fetchall()
        print("Nb lignes (source) :", n)

    # ELT
    transform("avis_film_fr_sample", "avis_film_fr_sample_transform")
    with engine.connect() as conn:
        n = conn.execute(text("SELECT COUNT(*) FROM avis_film_fr_sample_transform")).fetchall()
        print("Nb lignes (transformée) :", n)
