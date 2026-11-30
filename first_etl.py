import pandas as pd


#importation data frame
df = pd.read_csv("data/avis_film_fr_sample.csv", sep=";")

#lecture des 5 premieres lignes
print(df.head())
#affichage du nombre de ligne et de cologne
print(df.shape)

df = df.loc[df["review"].notna()]
df = df.loc[:, ["Id","review"]]
print(df.shape)