# Import de la librairie pandas
import pandas as pd
# Import de la fonction "create_engine" de la librairie SQLAlchemy
from sqlalchemy import create_engine

########################## 1 ##########################
# Lire le fichier csv qui se trouve dans le répertoire data
df = pd.read_csv(filepath_or_buffer="data/avis_film_fr_sample.csv", delimiter=';', header=0)

# Créer un engine de type sqlite qu'on appelle "data_warehouse.sqlite"
engine = create_engine('sqlite:///data_warehouse.sqlite')

# Créer une table dans notre base de données qui s'appelle 'avis_film_fr_sample'
df.to_sql(name='avis_film_fr_sample', con=engine)

########################## 2 ##########################
# Collecte des informations de la table dans un DataFrame à partir de "read_sql_query"
df_form_sqlite = pd.read_sql_query(sql="SELECT * FROM avis_film_fr_sample", con=engine)

# Affichage des premières lignes du DataFrame
df_form_sqlite.head()

# Collecte des informations de la table dans un DataFrame à partir de "read_sql_table"
df_form_sqlite_2 = pd.read_sql_table(table_name="avis_film_fr_sample", con=engine)

# Affichage des premières lignes du DataFrame
df_form_sqlite_2.head()

########################## 3 ##########################
from sqlalchemy import text

# Compter le nombre de ligne dans la table 'avis_film_fr_sample'
connection = engine.connect()
query = text("SELECT COUNT(*) FROM avis_film_fr_sample")
results = connection.execute(query).fetchall()
print(results)

########################## 4 ##########################
# Construire une fonction "extract" qui, à partir du chemin d'un fichier et du delimiter, charge ce dernier dans un DataFrame.
def extract(file_path: str, file_delimiter: str):
    return pd.read_csv(filepath_or_buffer=file_path, delimiter=file_delimiter)

# Construire une fonction "load" qui, à partir d'un DataFrame et le nom d'une table, 
# créée la table dans la base de données. Si la table existe déjà, on remplace les données.
def load(data_frame: pd.DataFrame, table_name: str):
    engine = create_engine('sqlite:///data_warehouse.sqlite')
    df.to_sql(name=table_name, con=engine, if_exists='replace')

# Construire une fonction "transform" qui, à partir d'un nom de table source  et d'un nom de table destination,
# supprime les lignes qui ne contiennent pas de commentaire, garde uniquement les colonnes 'Id' et 'review'
# et écrit les résultats dans la table de destination
def transform(source_table: str, target_table: str):
    engine = create_engine('sqlite:///data_warehouse.sqlite')
    connection = engine.connect()
    query = text(f"""
        CREATE TABLE {target_table} AS
            SELECT Id, review
            FROM {source_table}
            WHERE review IS NOT NULL;
        """)
    connection.execute(query)

# Extraire les données depuis le fichier "data/avis_film_fr_sample.csv"
extracted_data = extract(file_path="data/avis_film_fr_sample.csv", file_delimiter=';')
extracted_data.head()

# Chargement du DataFrame dans la table avis_film_fr_sample
load(data_frame=extracted_data, table_name="avis_film_fr_sample")

# Transformer les données et écriture dans la table "avis_film_fr_sample_transform"
transform(source_table="avis_film_fr_sample", target_table="avis_film_fr_sample_transform")

# Afficher la dimension de la table transofrmé pour s'assurer que tout est bon
transform_df = pd.read_sql_table(table_name="avis_film_fr_sample_transform", con=engine)
print(transform_df.shape)

transform_df.head()
