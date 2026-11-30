import os
import time
import pandas as pd

## Partie 4.1.1
df = pd.read_csv("data/avis_film_fr_sample.csv", delimiter=";")

# Dupliquer le DataFrame 10 000 fois
big = pd.concat([df] * 10000, ignore_index=True)
print("Dimension :", big.shape)

os.makedirs("output", exist_ok=True)

# Écriture CSV
start = time.time()
big.to_csv("output/avis_x10000.csv", index=False)
t_write_csv = time.time() - start

# Écriture parquet
start = time.time()
big.to_parquet("output/avis_x10000.parquet", index=False)
t_write_parquet = time.time() - start

print(f"Écriture CSV : {t_write_csv:.2f} s")
print(f"Écriture parquet : {t_write_parquet:.2f} s")

# Lecture CSV
start = time.time()
pd.read_csv("output/avis_x10000.csv")
t_read_csv = time.time() - start

# Lecture parquet
start = time.time()
pd.read_parquet("output/avis_x10000.parquet")
t_read_parquet = time.time() - start

print(f"Lecture CSV : {t_read_csv:.2f} s")
print(f"Lecture parquet : {t_read_parquet:.2f} s")

size_csv = os.path.getsize("output/avis_x10000.csv") / 1024 ** 2
size_parquet = os.path.getsize("output/avis_x10000.parquet") / 1024 ** 2

print(f"Taille CSV : {size_csv:.2f} Mo")
print(f"Taille parquet : {size_parquet:.2f} Mo")