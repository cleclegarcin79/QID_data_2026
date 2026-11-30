"""Partie 6.2 : assert et isinstance."""
import pandas as pd

from first_etl import extract, transform

df = transform(extract("data/avis_film_fr_sample.csv"))

assert df.shape[1] == 2, "Le DataFrame doit avoir 2 colonnes"
print(isinstance(df, pd.DataFrame))
assert isinstance(df, pd.DataFrame)

# Question 6 : cette assertion DOIT échouer
try:
    assert isinstance(df, str), "df n'est pas une chaîne"
except AssertionError as erreur:
    print("AssertionError attendue :", erreur)
