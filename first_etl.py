import pandas as pd

df = pd.read_csv("data/avis_film_fr_sample.csv", sep=";")

print(df.head(10))