###question 3 : import de pytest et des fonctions extract et transform
import pandas as pd
import pytest
from first_etl import extract, transform


###question 2 : exemples du cours
def test_somme_entier():
    assert 1 + 1 == 2
    assert 1 + 2 == 3
    assert 4 + 4 == 8


@pytest.fixture()
def data_list():
    my_list = [1, 2, 3]
    return [elem ** 2 for elem in my_list]


def test_element_in_my_list(data_list):
    assert 1 in data_list
    assert 2 not in data_list


def test_len_my_list(data_list):
    assert len(data_list) == 3


###question 4 : transform renvoie un DataFrame et a retire des colonnes
def test_transform():
    df = extract("data/avis_film_fr_sample.csv", ";")
    df_transform = transform(df)
    assert isinstance(df_transform, pd.DataFrame)
    assert df_transform.shape[1] < df.shape[1]


###question 5 : fixture contenant les donnees transformees
@pytest.fixture()
def data_transform():
    df = extract("data/avis_film_fr_sample.csv", ";")
    return transform(df)


### (a) la colonne review ne contient pas de valeurs null
def test_review_sans_null(data_transform):
    assert data_transform["review"].notna().all()
