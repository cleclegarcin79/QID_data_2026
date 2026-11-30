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
# l'écriture parquet est plus rapide que le CSV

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
# la lecture parquet est beaucoup plus rapide

size_csv = os.path.getsize("output/avis_x10000.csv") / 1024 ** 2
size_parquet = os.path.getsize("output/avis_x10000.parquet") / 1024 ** 2

print(f"Taille CSV : {size_csv:.2f} Mo")
print(f"Taille parquet : {size_parquet:.2f} Mo")

# Observations :
# Écriture. CSV 3.91 s contre parquet 0.31 s, soit environ 12 fois plus rapide en parquet.
# Lecture. CSV 1.34 s contre parquet 0.26 s, soit environ 5 fois plus rapide en parquet.
# Taille. CSV 532.33 Mo contre parquet 0.20 Mo, soit environ 2 600 fois plus léger en parquet.