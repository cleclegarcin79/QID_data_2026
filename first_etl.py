import pandas as pd

df = pd.read_csv("data/avis_film_fr_sample.csv", delimiter=";")
print(df.head(10))

### Part. 2 : Transform
# Dimension avant transformation
print(df.shape)

# Garder seulement les lignes qui ont un commentaire
df_t = df.loc[df["review"].notna(), :]

# Garder seulement les colonnes Id et review
df_t = df_t.loc[:, ["Id", "review"]]

# Dimension après transformation
print(df_t.shape)