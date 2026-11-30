# Import des librairies
import time
import pandas as pd

########################## 1 ##########################
# Lire le fichier "data/avis_film_fr_sample.csv"
df = pd.read_csv(filepath_or_buffer="data/avis_film_fr_sample.csv", delimiter=';', header=0)

# Dupliquer le DataFrame d'origine par 10 000. Utiliser la fonction concat de pandas.
df_vf = pd.concat([df]*10_000)

# Dimension du nouveau DataFrame
df_vf.shape

# Temps d'écriture au format CSV
start = time.time()
df_vf.to_csv(path_or_buf="data/test.csv")
end = time.time()
csv_write = end-start
print(f"Ecrire au format CSV prend {csv_write} secondes.")

# Temps d'écriture au format parquet
start = time.time()
df_vf.to_parquet("data/test.parquet")
end = time.time()
parquet_write = end-start
print(f"Ecrire  au format parquet prend {parquet_write} secondes.")

# Comparaison des temps d'exécution
print(f"Ecrire au format parquet est {csv_write/parquet_write} fois plus rapide")

########################## 2 ##########################
# Temps de chargment du fichier CSV précédemment écrit
start = time.time()
df_from_csv = pd.read_csv("data/test.csv")
end = time.time()
csv_read = end-start
print(f"Lire le fichier CSV prend {csv_read} secondes.")

# Temps de chargment du fichier parquet précédemment écrit
start = time.time()
df_from_parquet = pd.read_parquet("data/test.parquet")
end = time.time()
parquet_read = end-start
print(f"Lire le fichier parquet prend {parquet_read} secondes.")

# Comparaison des temps d'exécution
print(f"Lire au format parquet est {csv_read/parquet_read} fois plus rapide")

########################## 3 ##########################
import os

# Taille du fichier CSV
csv_size = os.path.getsize("data/test.csv")
print(f"Taille du fichier CSV : {csv_size/1_000} Ko")

# Taille du fichier parquet
parquet_size = os.path.getsize("data/test.parquet")
print(f"Taille du fichier parquet : {parquet_size/1_000} Ko")

# Comparaison des tailles des fichiers
print(f"Le format parquet prend {csv_size/parquet_size} fois moins de place.")

