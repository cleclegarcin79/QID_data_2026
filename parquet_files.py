# TD2 - Partie 4.1 : CSV contre Parquet
# Installer avant : pip install pyarrow fastparquet
import os
import time
import pandas as pd

# Fichiers lourds : on les met dans output_big/ (à exclure de Git, voir .gitignore)
os.makedirs("output_big", exist_ok=True)
CSV = "output_big/avis_x10000.csv"
PARQUET = "output_big/avis_x10000.parquet"

# 2. Lire et dupliquer 10 000 fois
df = pd.read_csv("data/avis_film_fr_sample.csv", sep=None, engine="python")
gros = pd.concat([df] * 10000, ignore_index=True)                       # (a)
print("Dimension :", gros.shape)

debut = time.time(); gros.to_csv(CSV, index=False)                      # (b)
t_ecriture_csv = time.time() - debut
debut = time.time(); gros.to_parquet(PARQUET, index=False)              # (c)
t_ecriture_parquet = time.time() - debut
print(f"Écriture CSV : {t_ecriture_csv:.2f} s | Parquet : {t_ecriture_parquet:.2f} s")   # (d)

# 3. Lecture
debut = time.time(); pd.read_csv(CSV)
t_lecture_csv = time.time() - debut
debut = time.time(); pd.read_parquet(PARQUET)                           # (a)
t_lecture_parquet = time.time() - debut
print(f"Lecture CSV : {t_lecture_csv:.2f} s | Parquet : {t_lecture_parquet:.2f} s")      # (b)

# 4. Taille des fichiers
taille_csv = os.path.getsize(CSV) / 1_000_000
taille_parquet = os.path.getsize(PARQUET) / 1_000_000                   # (a)
print(f"Taille CSV : {taille_csv:.1f} Mo | Parquet : {taille_parquet:.1f} Mo "
      f"({taille_csv / taille_parquet:.0f} fois plus petit)")          # (b)
