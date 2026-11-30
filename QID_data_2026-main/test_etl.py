
import pytest
import pandas as pd
import os

from first_etl import extract, transform

os.chdir(os.path.dirname(os.path.abspath(__file__)))


# Question 2 - Exemple du cours
def test_somme_entier():

    assert 1 + 1 == 2

    assert 1 + 2 == 3

    assert 4 + 4 == 8


# Question 2 - Exemple de fixture
@pytest.fixture()
def data_list():

    my_list = [1, 2, 3]

    return [elem ** 2 for elem in my_list]


def test_element_in_my_list(data_list):

    assert 1 in data_list

    assert 2 not in data_list


def test_len_my_list(data_list):

    assert len(data_list) == 3


# Question 4 - Test de la fonction transform
def test_transform():

    df = extract("data/avis_film_fr_sample.csv", ";")

    df_transform = transform(df)

    # Vérifier le type
    assert isinstance(df_transform, pd.DataFrame)

    # Vérifier que des colonnes ont été retirées
    assert df_transform.shape[1] < df.shape[1]

    # Vérifier le nombre de colonnes
    assert df_transform.shape[1] == 2


# Question 5 - Fixture des données transformées
@pytest.fixture()
def data_transform():

    df = extract("data/avis_film_fr_sample.csv", ";")

    df_transform = transform(df)

    return df_transform


# Question 5.a - Vérifier l'absence de valeurs nulles
def test_no_null_review(data_transform):

    assert data_transform["review"].isna().sum() == 0
