"""
TD2 - Partie 4.1 : comparer les formats CSV et parquet
(pip install pyarrow fastparquet)
"""
import os
import time

import pandas as pd

# Les gros fichiers vont dans output/ (dossier ignoré par git : le CSV fait plusieurs centaines de Mo)
os.makedirs("output", exist_ok=True)
CSV_PATH = "output/avis_film_fr_sample_x10000.csv"
PARQUET_PATH = "output/avis_film_fr_sample_x10000.parquet"

# ------------------------------------------------------------------
# 2. Lire le fichier d'origine
# ------------------------------------------------------------------
df = pd.read_csv("data/avis_film_fr_sample.csv", delimiter=";")
print("DataFrame d'origine :", df.shape)

# (a) Dupliquer le DataFrame 10 000 fois avec concat
df_big = pd.concat([df] * 10000, ignore_index=True)
print("DataFrame dupliqué :", df_big.shape)

# (b) Écrire au format CSV en mesurant le temps
debut = time.perf_counter()
df_big.to_csv(CSV_PATH, sep=";", index=False)
temps_ecriture_csv = time.perf_counter() - debut

# (c) Même chose au format parquet
debut = time.perf_counter()
df_big.to_parquet(PARQUET_PATH, index=False)
temps_ecriture_parquet = time.perf_counter() - debut

# (d) Comparer les temps d'écriture
print("\n=== Écriture ===")
print(f"CSV     : {temps_ecriture_csv:.2f} s")
print(f"Parquet : {temps_ecriture_parquet:.2f} s")
print(f"-> l'écriture en parquet est {temps_ecriture_csv / temps_ecriture_parquet:.1f} fois plus rapide")

# ------------------------------------------------------------------
# 3. Relire les fichiers en mesurant le temps
# ------------------------------------------------------------------
debut = time.perf_counter()
df_csv = pd.read_csv(CSV_PATH, delimiter=";")
temps_lecture_csv = time.perf_counter() - debut

# (a) Même chose pour le fichier parquet
debut = time.perf_counter()
df_parquet = pd.read_parquet(PARQUET_PATH)
temps_lecture_parquet = time.perf_counter() - debut

# (b) Comparer les temps de lecture
print("\n=== Lecture ===")
print(f"CSV     : {temps_lecture_csv:.2f} s")
print(f"Parquet : {temps_lecture_parquet:.2f} s")
print(f"-> la lecture en parquet est {temps_lecture_csv / temps_lecture_parquet:.1f} fois plus rapide")

# ------------------------------------------------------------------
# 4. Comparer la taille des fichiers
# ------------------------------------------------------------------
taille_csv = os.path.getsize(CSV_PATH)
taille_parquet = os.path.getsize(PARQUET_PATH)   # (a)

# (b) Comparer les tailles (conversion en Mo pour que ce soit lisible)
print("\n=== Taille des fichiers ===")
print(f"CSV     : {taille_csv / 1024**2:.1f} Mo")
print(f"Parquet : {taille_parquet / 1024**2:.1f} Mo")
print(f"-> le fichier parquet est {taille_csv / taille_parquet:.0f} fois plus petit")
