import pandas as pd
from first_etl import extract, transform

########################## 1 ##########################
# Lire les données "data/avis_film_fr_sample.csv" et appliquer la fonction transform
raw_data = extract("data/avis_film_fr_sample.csv",file_delimiter=";")
clean_data = transform(raw_data)

# Validons que le DataFrame transformé a 2 colonnes
assert len(clean_data.columns) == 2

# Determiner si le DataFrame transformé est bien de type pd.DataFrame
isinstance(clean_data, pd.DataFrame)

# Combiner le code précédent avec assert
assert isinstance(clean_data, pd.DataFrame)

# Utiliser à nouveau l'instruction assert
# mais en testant si le DataFrame transformé est de type str
assert isinstance(clean_data, str)