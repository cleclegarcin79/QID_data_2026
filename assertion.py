###question 1 : import des fonctions extract et transform
import pandas as pd
from first_etl import extract, transform

###question 2 : extraction et transformation
df = extract("data/avis_film_fr_sample.csv", ";")
df = transform(df)

###question 3 : le DataFrame transforme a bien 2 colonnes
print(df.shape[1] == 2)  # True

###question 4 : le DataFrame transforme est bien de type pd.DataFrame
print(isinstance(df, pd.DataFrame))  # True

###question 5 : combinaison avec assert (rien ne se passe si c'est vrai)
assert df.shape[1] == 2, "Le DataFrame transforme doit avoir 2 colonnes"
assert isinstance(df, pd.DataFrame), "transform doit renvoyer un DataFrame"
print("Les assertions sont valides")

###question 6 : test du type str -> leve une AssertionError
assert isinstance(df, str), "Le DataFrame transforme n'est pas de type str"
