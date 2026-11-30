import pandas as pd
from sqlalchemy import create_engine, inspect, text

## Partie 3.1.2
df = pd.read_csv("data/avis_film_fr_sample.csv", delimiter=";")

engine = create_engine("sqlite:///data_warehouse.sqlite")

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