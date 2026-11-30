"""Partie 4.1 : CSV contre Parquet. Installation : pip install pyarrow fastparquet"""
import os
import time

import pandas as pd


def chrono(libelle, fonction):
    debut = time.perf_counter()
    resultat = fonction()
    print(f"{libelle} : {time.perf_counter() - debut:.3f} s")
    return resultat


os.makedirs("output", exist_ok=True)
df = pd.read_csv("data/avis_film_fr_sample.csv", sep=";")
gros_df = pd.concat([df] * 10_000, ignore_index=True)
print("Dimension :", gros_df.shape)

csv, parquet = "output/gros.csv", "output/gros.parquet"

chrono("Écriture CSV", lambda: gros_df.to_csv(csv, sep=";", index=False))
chrono("Écriture Parquet", lambda: gros_df.to_parquet(parquet, index=False))
chrono("Lecture CSV", lambda: pd.read_csv(csv, sep=";"))
chrono("Lecture Parquet", lambda: pd.read_parquet(parquet))

print(f"Taille CSV : {os.path.getsize(csv)} octets")
print(f"Taille Parquet : {os.path.getsize(parquet)} octets")
