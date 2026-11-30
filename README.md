# QID_data_2026 - Mohsine Elghandour

Repo de travail du cours « Qualité, Intégrité et Disponibilité des données » (2A SD et SSI).
Je travaille sur ma branche `Mohsine_Elghandour`, sur laquelle je pousse mes TP au fur et à mesure.

## TD2 : ETL (Extract, Transform & Load)

Dans ce TD, je construis mes premiers pipelines de données en Python : d'abord un ETL avec pandas, puis un ELT avec SQLAlchemy et SQLite.

Les données de départ sont des avis de films : `data/avis_film_fr_sample.csv`. Le fichier contient 101 avis, avec les colonnes `Id`, `film-url` et `review`, séparées par des `;`.

### Avancement

| Partie | Script | État |
|---|---|---|
| 2. Premier ETL | `first_etl.py` | Terminé |
| 3. Premier ELT | `first_elt.py` | Terminé |
| 4.1 Format parquet | `parquet_files.py` | À faire |
| 4.2 JSON imbriqués | `nested_json_files.py` | À faire |
| 5. Logging | `logging_manipulation.py` | À faire |
| 6.1 Tests de bout en bout | `end_to_end_testing.py` | À faire |
| 6.2 assert et isinstance | `assertion.py` | À faire |
| 6.3 pytest | `test_etl.py` | À faire |

### Installation

```bash
python -m venv .venv
.venv\Scripts\activate          # sous Windows
pip install pandas sqlalchemy pyarrow fastparquet pytest
```

Je lance les scripts depuis la racine du repo, parce que les chemins vers `data/` sont relatifs :

```bash
python first_etl.py
python first_elt.py
```

### Partie 2 : ETL avec pandas (`first_etl.py`)

- **Extract** : je lis le CSV avec `pd.read_csv` et le séparateur `;`, puis je vérifie le chargement avec `head()`.
- **Transform** : avec `.loc`, je supprime les lignes sans commentaire, puis je garde seulement les colonnes `Id` et `review`. Le DataFrame passe de (101, 3) à (99, 2) : 2 avis n'avaient pas de commentaire.
- **Load** : j'écris le résultat dans `output/avis_film_fr_sample_transform.csv`, avec `;` comme séparateur et sans l'index. Le dossier `output` est créé avec `os.makedirs` s'il n'existe pas.

J'ai ensuite regroupé ces étapes dans trois fonctions `extract`, `transform` et `load`. Je les ai placées en haut du fichier et j'ai mis les exercices dans un bloc `if __name__ == "__main__":`. Comme ça, je peux importer les fonctions dans les scripts des parties 5 et 6 sans relancer tout le fichier.

Dans `transform`, je renumérote l'index avec `reset_index(drop=True)`. Sans ça, le DataFrame transformé garde des trous dans son index et `equals()` renverrait `False` quand je le compare au fichier relu après le load (partie 6).

### Partie 3 : ELT avec SQLAlchemy et SQLite (`first_elt.py`)

- Je crée une base SQLite `data_warehouse.sqlite` avec `create_engine`. C'est un simple fichier, créé automatiquement au premier lancement.
- **Load** : je charge les données brutes du CSV dans la table `avis_film_fr_sample` avec `to_sql`. Si la table existe déjà, elle est remplacée.
- Je relis la table avec `read_sql_query` et `read_sql_table`, et je compte les lignes avec une requête `SELECT COUNT(*)` : il y en a bien 101.
- **Transform** : tout se fait en SQL. Je crée la table `avis_film_fr_sample_transform` avec `CREATE TABLE ... AS SELECT Id, review ... WHERE review IS NOT NULL`. J'obtiens 99 lignes et 2 colonnes, comme avec l'ETL.

Remarque : la méthode `engine.table_names()` donnée dans le sujet n'existe plus depuis SQLAlchemy 2.0. J'utilise `inspect(engine).get_table_names()` à la place.

### ETL ou ELT ?

Avec l'ETL, je transforme les données en Python avant de les écrire dans la destination. Avec l'ELT, je charge d'abord les données brutes dans la base, puis je fais la transformation directement dans la base en SQL. Sur ce jeu de données, j'arrive au même résultat dans les deux cas (99 avis avec `Id` et `review`). L'avantage de l'ELT, c'est que je garde aussi la table brute dans la base si j'ai besoin de refaire une autre transformation plus tard.

### Fichiers générés

Le dossier `output/` et le fichier `data_warehouse.sqlite` sont recréés à chaque exécution des scripts, donc je ne les pousse pas sur le repo.