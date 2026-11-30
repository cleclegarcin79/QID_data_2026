import os
import time
import pandas as pd

file = pd.read_csv("data/avis_film_fr_sample.csv", sep=";")

if not os.path.exists("output"):
    os.makedirs("output")

### dupliquer le DataFrame d'origine 10 000 fois avec concat
df_big = pd.concat([file] * 10000, ignore_index=True)
print(df_big.shape)

### ecriture au format CSV + mesure du temps d'execution
debut = time.time()
df_big.to_csv("output/avis_film_fr_sample_big.csv", sep=";", index=False)
temps_csv = time.time() - debut
print(f"CSV     : {temps_csv:.2f} s")

### ecriture au format parquet + mesure du temps d'execution
debut = time.time()
df_big.to_parquet("output/avis_film_fr_sample_big.parquet", index=False)
temps_parquet = time.time() - debut
print(f"Parquet : {temps_parquet:.2f} s")

###  comparaison des temps d'ecriture
print(f"Ecriture : Parquet est {temps_csv / temps_parquet:.1f} fois plus rapide que CSV")

"""(1010000, 3)
CSV     : 17.17 s
Parquet : 0.35 s
Parquet est 48.6 fois plus rapide que CSV
Taille CSV     : 557.9 Mo
Taille Parquet : 0.3 Mo
"""




### lecture du fichier CSV + mesure du temps d'execution
debut = time.time()
df_csv = pd.read_csv("output/avis_film_fr_sample_big.csv", sep=";")
temps_lecture_csv = time.time() - debut
print(df_csv.shape)
print(f"Lecture CSV     : {temps_lecture_csv:.2f} s")

### lecture du fichier parquet + mesure du temps d'execution
debut = time.time()
df_parquet = pd.read_parquet("output/avis_film_fr_sample_big.parquet")
temps_lecture_parquet = time.time() - debut
print(df_parquet.shape)
print(f"Lecture Parquet : {temps_lecture_parquet:.2f} s")

### comparaison des temps de lecture
print(f"Lecture : Parquet est {temps_lecture_csv / temps_lecture_parquet:.1f} fois plus rapide que CSV")


### 4. taille du fichier CSV avec os.path.getsize (en octets, converti en Mo)
taille_csv = os.path.getsize("output/avis_film_fr_sample_big.csv") / 1e6
print(f"Taille CSV     : {taille_csv:.1f} Mo")

### (a) taille du fichier parquet
taille_parquet = os.path.getsize("output/avis_film_fr_sample_big.parquet") / 1e6
print(f"Taille Parquet : {taille_parquet:.1f} Mo")

### (b) comparaison des tailles
print(f"Le fichier Parquet est {taille_csv / taille_parquet:.0f} fois plus petit que le CSV")




