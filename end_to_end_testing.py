# TD2 - Partie 6.1 : tests de bout en bout
import pandas as pd
from first_etl import extract, transform, load

# 1. ETL complet puis vérification que rien ne s'est perdu au chargement
donnees = extract("data/avis_film_fr_sample.csv")
transformees = transform(donnees)
load(transformees, "avis_film_fr_sample_transform.csv")
relu = extract("output/avis_film_fr_sample_transform.csv", ";")
# reset_index : le filtre garde les anciens numéros de ligne, le fichier relu repart de 0
print("Données identiques après load :",
      relu.equals(transformees.reset_index(drop=True)))

# 2. Préparer 3 jeux de test
donnees.iloc[0:0].to_csv("data/no_data.csv", index=False)                           # (a) aucune ligne
donnees.loc[donnees["review"].notna()].to_csv("data/no_missing_values.csv", index=False)  # (b)
donnees.drop(columns=["review"]).to_csv("data/no_review_column.csv", index=False)   # (c)

# 3. Lancer l'ETL sur chaque cas et observer le comportement
for nom in ["no_data", "no_missing_values", "no_review_column"]:
    try:
        df = transform(extract(f"data/{nom}.csv", ","))
        load(df, f"{nom}_transform.csv")
        print(f"{nom} : OK, dimension {df.shape}")
    except KeyError as err:
        print(f"{nom} : échec attendu, colonne manquante {err}")
