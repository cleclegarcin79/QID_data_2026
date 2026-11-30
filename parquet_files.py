import os
import time
import pandas as pd

df = pd.read_csv("data/avis_film_fr_sample.csv", delimiter=";")
df = pd.concat([df] * 10000, ignore_index=True)
print("Dimension :", df.shape)

os.makedirs("output", exist_ok=True)
csv_path, pq_path = "output/big.csv", "output/big.parquet"

# Ecriture
t = time.time(); df.to_csv(csv_path, index=False); t_csv_w = time.time() - t
t = time.time(); df.to_parquet(pq_path); t_pq_w = time.time() - t
print(f"Ecriture : CSV {t_csv_w:.2f}s | parquet {t_pq_w:.2f}s")

# Lecture
t = time.time(); pd.read_csv(csv_path); t_csv_r = time.time() - t
t = time.time(); pd.read_parquet(pq_path); t_pq_r = time.time() - t
print(f"Lecture  : CSV {t_csv_r:.2f}s | parquet {t_pq_r:.2f}s")

# Taille
s_csv, s_pq = os.path.getsize(csv_path), os.path.getsize(pq_path)
print(f"Taille   : CSV {s_csv/1e6:.1f} Mo | parquet {s_pq/1e6:.1f} Mo")
