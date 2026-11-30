import pandas as pd
from first_etl import extract, transform, load

SRC = "data/avis_film_fr_sample.csv"

# 1. Le fichier chargé est-il égal au DataFrame transformé ?
df_t = transform(extract(SRC))
load(df_t, "avis_film_fr_sample_transform.csv")
df_loaded = extract("output/avis_film_fr_sample_transform.csv")
print("Données identiques après load :", df_t.reset_index(drop=True).equals(df_loaded))

# 2. Trois jeux de test
df = extract(SRC)
df.iloc[0:0].to_csv("data/no_data.csv", sep=";", index=False)
df.dropna().to_csv("data/no_missing_values.csv", sep=";", index=False)
df.drop(columns="review").to_csv("data/no_review_column.csv", sep=";", index=False)

# 3. ETL sur chaque jeu
for name in ["no_data", "no_missing_values", "no_review_column"]:
    try:
        out = transform(extract(f"data/{name}.csv"))
        load(out, f"{name}_transform.csv")
        print(f"{name} : OK, dimension {out.shape}")
    except KeyError as e:
        print(f"{name} : erreur, colonne manquante {e}")
