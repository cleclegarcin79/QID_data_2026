import pandas as pd

df = pd.read_csv("data/avis_film_fr_sample.csv", sep=";")

print(df.head(10))

print("Dimension initiale :", df.shape)

df = df.loc[df["review"].notna()]

df = df.loc[:, ["Id", "review"]]

print("Dimension transformée :", df.shape)