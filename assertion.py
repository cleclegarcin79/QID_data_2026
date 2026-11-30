# TD2 - Partie 6.2 : assert et isinstance
import pandas as pd
from first_etl import extract, transform                        # 1.

df = transform(extract("data/avis_film_fr_sample.csv"))         # 2.

assert df.shape[1] == 2                                         # 3. deux colonnes
print(isinstance(df, pd.DataFrame))                             # 4. True
assert isinstance(df, pd.DataFrame), "Ce n'est pas un DataFrame"  # 5.
assert isinstance(df, str), "Le DataFrame n'est pas de type str"  # 6. lève AssertionError (voulu)
