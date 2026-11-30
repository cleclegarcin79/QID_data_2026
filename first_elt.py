import pandas as pd
from sqlalchemy import create_engine, inspect, text

engine = create_engine("sqlite:///data_warehouse.sqlite")

## Partie 3.1.4
def extract(path, delimiter=";"):
    return pd.read_csv(path, delimiter=delimiter)

def load(df, table_name):
    df.to_sql(table_name, engine, if_exists="replace", index=False)

def transform(source_table, destination_table):
    with engine.begin() as connection:
        connection.execute(text(f"DROP TABLE IF EXISTS {destination_table}"))
        connection.execute(text(
            f"CREATE TABLE {destination_table} AS "
            f"SELECT Id, review FROM {source_table} "
            f"WHERE review IS NOT NULL"
        ))

if __name__ == "__main__":
    ## Partie 3.1.2
    df = pd.read_csv("data/avis_film_fr_sample.csv", delimiter=";")

    df.to_sql("avis_film_fr_sample", engine, if_exists="replace", index=False)

    print(inspect(engine).get_table_names())

    df_query = pd.read_sql_query("SELECT * FROM avis_film_fr_sample", engine)
    print(df_query.head())

    df_table = pd.read_sql_table("avis_film_fr_sample", engine)
    print(df_table.head())

    ## Partie 3.1.3
    with engine.connect() as connection:
        results = connection.execute(text("SELECT * FROM avis_film_fr_sample LIMIT 5")).fetchall()
        print(results)

        nb = connection.execute(text("SELECT COUNT(*) FROM avis_film_fr_sample")).scalar()
        print("Nombre de lignes :", nb)

    ## Partie 3.1.4
    data = extract("data/avis_film_fr_sample.csv")
    load(data, "avis_film_fr_sample")
    transform("avis_film_fr_sample", "avis_film_fr_sample_transform")

    df_transform = pd.read_sql_table("avis_film_fr_sample_transform", engine)
    print("Dimension de la table transformée :", df_transform.shape)