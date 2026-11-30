"""
TD2 - Partie 6.3 : tests unitaires avec pytest
(pip install pytest, puis lancer la commande "pytest" depuis la racine du repo)
"""
import pandas as pd
import pytest

# 3. Importer les fonctions extract et transform depuis first_etl.py
from first_etl import extract, transform

SAMPLE = "data/avis_film_fr_sample.csv"


# ------------------------------------------------------------------
# 2. Rejouer les cas présentés dans le sujet
# ------------------------------------------------------------------
def test_somme_entier():
    assert 1 + 1 == 2


def test_somme_entier_plusieurs_assert():
    assert 1 + 1 == 2
    assert 1 + 2 == 3
    assert 4 + 4 == 8


@pytest.fixture()
def data_list():
    my_list = [1, 2, 3]
    return [elem ** 2 for elem in my_list]   # -> [1, 4, 9]


# Dans le sujet, ces tests utilisent "my_list", qui n'existe pas en dehors de la fixture
# (NameError). On utilise directement la fixture data_list passée en paramètre.
def test_element_in_my_list(data_list):
    assert 1 in data_list
    assert 2 not in data_list


def test_len_my_list(data_list):
    assert len(data_list) == 3


# ------------------------------------------------------------------
# 4. transform renvoie un DataFrame et a retiré des colonnes
# ------------------------------------------------------------------
def test_transform_renvoie_dataframe_et_retire_colonnes():
    df = extract(SAMPLE, ";")
    df_transform = transform(df)
    assert isinstance(df_transform, pd.DataFrame)
    assert df_transform.shape[1] < df.shape[1]


# ------------------------------------------------------------------
# 5. Fixture qui contient les données transformées
# ------------------------------------------------------------------
@pytest.fixture()
def donnees_transformees():
    df = extract(SAMPLE, ";")
    return transform(df)


# (a) La colonne review ne contient pas de valeurs null
def test_review_sans_valeur_null(donnees_transformees):
    assert donnees_transformees["review"].isnull().sum() == 0
