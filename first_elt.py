import pandas as pd
from sqlalchemy import create_engine, text

### connexion a la base de donnees
engine = create_engine("sqlite:///data_warehouse.sqlite")


###fonction extract : charger un fichier dans un DataFrame
def extract(chemin, delimiter):
    df = pd.read_csv(chemin, sep=delimiter)
    return df


###fonction load : creer la table dans la base a partir du DataFrame
### (si la table existe deja, les donnees sont remplacees)
def load(df, nom_table):
    df.to_sql(name=nom_table, con=engine, if_exists="replace", index=False)


###fonction transform : supprimer les lignes sans commentaire, garder Id et review
def transform(table_source, table_destination):
    with engine.begin() as connection:  # begin() valide (commit) automatiquement
        connection.execute(text(f"DROP TABLE IF EXISTS {table_destination}"))
        connection.execute(text(
            f"CREATE TABLE {table_destination} AS "
            f"SELECT Id, review FROM {table_source} "
            f"WHERE review IS NOT NULL"
        ))


###execution de notre premier ELT
df = extract("data/avis_film_fr_sample.csv", ";")
load(df, "avis_film_fr_sample")
transform("avis_film_fr_sample", "avis_film_fr_sample_transform")

###dimension de la table transformee
df_transform = pd.read_sql_table("avis_film_fr_sample_transform", con=engine)
print(df_transform.shape)
