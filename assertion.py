import pandas as pd
from first_etl import extract, transform

df = transform(extract("data/avis_film_fr_sample.csv"))

assert df.shape[1] == 2                    # 2 colonnes
print(isinstance(df, pd.DataFrame))        # True
assert isinstance(df, pd.DataFrame)
assert isinstance(df, str), "Le DataFrame n'est pas de type str"  # lève AssertionError (voulu)
