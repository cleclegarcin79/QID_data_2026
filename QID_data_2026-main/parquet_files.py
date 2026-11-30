
import pandas as pd
import os
import time

os.chdir(os.path.dirname(os.path.abspath(__file__)))

pd.set_option("display.max_columns", None)

os.makedirs("output", exist_ok=True)

# 2 - Lecture du fichier CSV
df = pd.read_csv("data/avis_film_fr_sample.csv", delimiter=";")

print("Dimension initiale :", df.shape)

# 2.a - Duplication par 10 000
df = pd.concat([df] * 10000, ignore_index=True)

print("Dimension après duplication :", df.shape)


# 2.b - Écriture CSV
debut = time.time()

df.to_csv(
    "output/avis_film_fr_big.csv",
    sep=";",
    index=False
)

temps_ecriture_csv = time.time() - debut


# 2.c - Écriture Parquet
debut = time.time()

df.to_parquet(
    "output/avis_film_fr_big.parquet",
    engine="pyarrow",
    index=False
)

temps_ecriture_parquet = time.time() - debut


# 2.d - Comparaison des écritures
print("\n--- Temps d'écriture ---")

print("CSV :", temps_ecriture_csv, "s")
print("Parquet :", temps_ecriture_parquet, "s")

print("Rapport CSV/Parquet :",
      temps_ecriture_csv / temps_ecriture_parquet)

# Libérer la mémoire
del df


# 3 - Lecture CSV
debut = time.time()

df_csv = pd.read_csv(
    "output/avis_film_fr_big.csv",
    delimiter=";"
)

temps_lecture_csv = time.time() - debut

del df_csv


# 3.a - Lecture Parquet
debut = time.time()

df_parquet = pd.read_parquet(
    "output/avis_film_fr_big.parquet",
    engine="pyarrow"
)

temps_lecture_parquet = time.time() - debut

del df_parquet


# 3.b - Comparaison des lectures
print("\n--- Temps de lecture ---")

print("CSV :", temps_lecture_csv, "s")
print("Parquet :", temps_lecture_parquet, "s")

print("Rapport CSV/Parquet :",
      temps_lecture_csv / temps_lecture_parquet)


# 4 - Taille CSV
taille_csv = os.path.getsize(
    "output/avis_film_fr_big.csv"
)

# 4.a - Taille Parquet
taille_parquet = os.path.getsize(
    "output/avis_film_fr_big.parquet"
)

# 4.b - Comparaison des tailles
print("\n--- Taille des fichiers ---")

print("CSV :", taille_csv / 1024**2, "Mio")
print("Parquet :", taille_parquet / 1024**2, "Mio")

print("Rapport CSV/Parquet :",
      taille_csv / taille_parquet)

reduction = (1 - taille_parquet / taille_csv) * 100

print("Réduction de la taille :", reduction, "%")
