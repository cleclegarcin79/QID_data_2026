import pandas as pd
import os


#importation data frame
df = pd.read_csv("data/avis_film_fr_sample.csv", sep=";")

#lecture des 5 premieres lignes
print(df.head())
#affichage du nombre de ligne et de cologne
print(df.shape)

#suppression des lignes de review vide
df = df.loc[df["review"].notna()]
#conservation des colonnes Id et review
df = df.loc[:, ["Id","review"]]
print(df.shape)
#creation folder
os.makedirs("output", exist_ok=True)
#creation csv
df.to_csv("output/avis_film_fr_sample.csv", sep=";", index=False)
