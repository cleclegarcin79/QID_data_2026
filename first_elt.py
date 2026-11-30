import os
import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy import text

file = pd.read_csv("data/avis_film_fr_sample.csv", sep=";")
pd.set_option("display.max_columns",None)
print(file.head(10))


###dimension du dataframe
print(file.shape)


###suppression des lignes sans commentaire
file = file.loc[file["review"].notna()]
print(file.head(10))
print(file.shape)

###garder les colonnes id et rewiew
file = file.loc[:, ["Id", "review"]]
print(file.head(10))
print(file.shape)

###ecrire dans un repertoire nommer output
if not os.path.exists("output"):
    os.makedirs("output")
file.to_csv("output/avis_film_fr_sample.csv", sep=";", index=False)


###fonction extract : charger un fichier dans un DataFrame
def extract(chemin, delimiter):
    df = pd.read_csv(chemin, sep=delimiter)
    return df


###fonction transform : appliquer le filtre realise precedemment
def transform(df):
    df = df.loc[df["review"].notna()]
    df = df.loc[:, ["Id", "review"]]
    return df


###fonction load : ecrire un DataFrame en csv dans le dossier output
def load(df, nom_fichier):
    if not os.path.exists("output"):
        os.makedirs("output")
    df.to_csv(os.path.join("output", nom_fichier), sep=";", index=False)


###execution de notre premier ETL
df = extract("data/avis_film_fr_sample.csv", ";")
df = transform(df)
load(df, "avis_film_fr_sample_transform.csv")
print(df.shape)

##part 3 
###lire csv avec sqlalchemy
### (a) lecture du fichier csv du repertoire data
df_avis = pd.read_csv("data/avis_film_fr_sample.csv", sep=";")
print(df_avis.head())
print(df_avis.shape)

##"créer son engine"
engine = create_engine('sqlite:///data_warehouse.sqlite')
data_warehouse = engine.connect()

###  creation de la table avis_film_fr_sample avec to_sql()
df_avis.to_sql(
    name="avis_film_fr_sample",  # nom de la table
    con=engine,                  # connexion a la base
    if_exists="replace",         # remplace la table si elle existe deja
    index=False,                 # ne pas ecrire l'index pandas comme colonne
)


### lecture de la table avec read_sql_query (requete SQL)
df_query = pd.read_sql_query(text("SELECT * FROM avis_film_fr_sample"), con=engine)
print(df_query.head())
print(df_query.shape)

### verification : le DataFrame lu est identique a celui ecrit
print("read_sql_query identique au csv :", df_query.equals(df_avis))


### lecture de la table avec read_sql_table (nom de la table, sans SQL)
df_table = pd.read_sql_table("avis_film_fr_sample", con=engine)
print(df_table.head())
print(df_table.shape)
print("read_sql_table identique au csv :", df_table.equals(df_avis))




### executer une requete SQL directement avec SQLAlchemy
query = text("SELECT * FROM avis_film_fr_sample LIMIT 5")
results = data_warehouse.execute(query).fetchall()
print(results)

###compter le nombre de ligne 
query = text("SELECT COUNT(*) FROM avis_film_fr_sample")
results = data_warehouse.execute(query).fetchall()
print(results)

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