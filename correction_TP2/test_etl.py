import pytest
import pandas as pd
from first_etl import extract, transform

########################## 1 ##########################
# Testons que la fonction transform renvoie un DataFrame et 
# que la transformation a retiré des colonnes
def test_transformed_data():
    raw_data = extract("data/avis_film_fr_sample.csv", file_delimiter=";")
    clean_data = transform(raw_data)
    
    # Test que la fonction transform renvoie un DataFrame
    assert isinstance(clean_data, pd.DataFrame)
    
    # Test que la transformation a retiré des colonnes
    assert len(clean_data.columns) < len(raw_data.columns)
    
########################## 2 ##########################
# Créer une fixture qui contient les données transformées
@pytest.fixture()
def clean_data():
    raw_data = extract("data/avis_film_fr_sample.csv", file_delimiter=";")
    clean_data = transform(raw_data)
    return clean_data

# Testons que la colonne review ne contient pas de valeurs null
def test_non_null_value(clean_data):
    assert clean_data[clean_data["review"].isnull()].shape[0] == 0
