import pandas as pd
import os


df = pd.read_csv("data/avis_film_fr_sample.csv", delimiter=";")
print(df.head(10))

### Partie 2.2 : Transform
# Dimension avant transformation
print(df.shape)

# Garder seulement les lignes qui ont un commentaire
df_t = df.loc[df["review"].notna(), :]

# Garder seulement les colonnes Id et review
df_t = df_t.loc[:, ["Id", "review"]]

# Dimension après transformation
print(df_t.shape)

### Partie 2.3 : Load
# Créer le dossier output s'il n'existe pas
os.makedirs("output", exist_ok=True)

# Écrire le fichier
df_t.to_csv("output/avis_film_fr_sample_transform.csv", sep=";", index=False)
