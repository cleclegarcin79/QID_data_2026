import pandas as pd

file = pd.read_csv("data/avis_film_fr_sample.csv", sep=";")
pd.set_option("display.max_columns", None)
print(file.head(10))
