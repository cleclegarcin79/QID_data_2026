# TD2 - Partie 6.3 : tests unitaires avec pytest
# Installer avant : pip install pytest     puis lancer : pytest
import pandas as pd
import pytest
from first_etl import extract, transform


# 2. Cas présentés dans le sujet
def test_somme_entier():
    assert 1 + 1 == 2
    assert 1 + 2 == 3
    assert 4 + 4 == 8


@pytest.fixture()
def data_list():
    my_list = [1, 2, 3]
    return [elem ** 2 for elem in my_list]      # [1, 4, 9]


def test_element_in_my_list(data_list):
    assert 1 in data_list
    assert 2 not in data_list


def test_len_my_list(data_list):
    assert len(data_list) == 3


# 4. transform renvoie un DataFrame et retire des colonnes
def test_transform():
    brut = extract("data/avis_film_fr_sample.csv")
    resultat = transform(brut)
    assert isinstance(resultat, pd.DataFrame)
    assert resultat.shape[1] < brut.shape[1]


# 5. Fixture avec les données transformées
@pytest.fixture()
def donnees_transformees():
    return transform(extract("data/avis_film_fr_sample.csv"))


def test_review_sans_null(donnees_transformees):          # 5.(a)
    assert donnees_transformees["review"].isnull().sum() == 0
