
import pandas as pd
import os

from first_etl import extract, transform

os.chdir(os.path.dirname(os.path.abspath(__file__)))


# Question 2 - Extract et Transform
df = extract("data/avis_film_fr_sample.csv", ";")

df_transform = transform(df)


# Question 3 - Vérifier le nombre de colonnes
assert df_transform.shape[1] == 2

print("Le DataFrame possède bien deux colonnes")


# Question 4 - Vérifier le type
print(isinstance(df_transform, pd.DataFrame))


# Question 5 - Combiner assert et isinstance
assert isinstance(df_transform, pd.DataFrame)

print("Le résultat est bien un DataFrame")


# Question 6 - Tester un mauvais type
assert isinstance(df_transform, str)
