"""
TD2 - Partie 6.2 : les mots-clés assert et isinstance
"""
import pandas as pd

# 1. Importer extract et transform depuis first_etl.py
from first_etl import extract, transform

# 2. Extraire les données et appliquer transform
df = extract("data/avis_film_fr_sample.csv", ";")
df_transform = transform(df)

# 3. Vérifier que le DataFrame transformé a 2 colonnes
print("Le DataFrame transformé a 2 colonnes :", df_transform.shape[1] == 2)

# 4. Vérifier que le DataFrame transformé est bien de type pd.DataFrame (fonction intégrée isinstance)
print("Le DataFrame transformé est un pd.DataFrame :", isinstance(df_transform, pd.DataFrame))

# 5. Combiner avec assert : si tout est vrai, il ne se passe rien
assert df_transform.shape[1] == 2, "Le DataFrame transformé devrait avoir 2 colonnes"
assert isinstance(df_transform, pd.DataFrame), "Le résultat devrait être un DataFrame"
print("Les deux assert sont passés sans erreur")

# 6. assert en testant si le DataFrame transformé est de type 'str' -> faux, donc AssertionError
try:
    assert isinstance(df_transform, str), "Le DataFrame transformé n'est pas de type str"
except AssertionError as erreur:
    print("AssertionError levée :", erreur)
