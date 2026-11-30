# QID_data_2026 - Mohsine Elghandour

Repo de travail du cours « Qualité, Intégrité et Disponibilité des données » (2A SD et SSI).
Je travaille sur ma branche `Mohsine_Elghandour`, sur laquelle je pousse mes TP au fur et à mesure.

## TD2 : ETL (Extract, Transform & Load)

Dans ce TD, je construis mes premiers pipelines de données en Python : un ETL avec pandas, puis un ELT avec SQLAlchemy et SQLite. Je compare ensuite les formats CSV et parquet, je transforme un JSON imbriqué en tableau, j'ajoute des logs à mon pipeline et je le teste.

Les données de départ sont dans le dossier `data/` :
- `avis_film_fr_sample.csv` : 101 avis de films, avec les colonnes `Id`, `film-url` et `review`, séparées par des `;` ;
- `ecoles_par_niveau.json` : les matières et les enseignants de plusieurs écoles, par niveau.

### Avancement

| Partie | Script | État |
|---|---|---|
| 2. Premier ETL | `first_etl.py` | Terminé |
| 3. Premier ELT | `first_elt.py` | Terminé |
| 4.1 Format parquet | `parquet_files.py` | Terminé |
| 4.2 JSON imbriqués | `nested_json_files.py` | Terminé |
| 5. Logging | `logging_manipulation.py` | Terminé |
| 6.1 Tests de bout en bout | `end_to_end_testing.py` | Terminé |
| 6.2 assert et isinstance | `assertion.py` | Terminé |
| 6.3 pytest | `test_etl.py` | Terminé |

### Installation

```bash
python -m venv .venv
.venv\Scripts\activate          # sous Windows
pip install pandas sqlalchemy pyarrow fastparquet pytest
```

Je lance tous les scripts depuis la racine du repo, parce que les chemins vers `data/` sont relatifs :

```bash
python first_etl.py
python first_elt.py
python parquet_files.py
python nested_json_files.py
python logging_manipulation.py
python end_to_end_testing.py
python assertion.py
pytest
```

---

### Partie 2 : ETL avec pandas (`first_etl.py`)

- **Extract** : je lis le CSV avec `pd.read_csv` et le séparateur `;`, puis je vérifie le chargement avec `head()`.
- **Transform** : avec `.loc`, je supprime les lignes sans commentaire, puis je garde seulement les colonnes `Id` et `review`. Le DataFrame passe de (101, 3) à (99, 2) : 2 avis n'avaient pas de commentaire.
- **Load** : j'écris le résultat dans `output/avis_film_fr_sample_transform.csv`, avec `;` comme séparateur et sans l'index. Le dossier `output` est créé avec `os.makedirs` s'il n'existe pas.

J'ai ensuite regroupé ces étapes dans trois fonctions `extract`, `transform` et `load`. Je les ai placées en haut du fichier et j'ai mis les exercices dans un bloc `if __name__ == "__main__":`. Comme ça, j'importe ces fonctions dans les scripts de la partie 6 sans relancer tout le fichier.

Dans `transform`, je renumérote l'index avec `reset_index(drop=True)`. Sans ça, le DataFrame transformé garde des trous dans son index et `equals()` renverrait `False` quand je le compare au fichier relu après le load.

### Partie 3 : ELT avec SQLAlchemy et SQLite (`first_elt.py`)

- Je crée une base SQLite `data_warehouse.sqlite` avec `create_engine`. C'est un simple fichier, créé automatiquement au premier lancement.
- **Load** : je charge les données brutes du CSV dans la table `avis_film_fr_sample` avec `to_sql`. Si la table existe déjà, elle est remplacée.
- Je relis la table avec `read_sql_query` et `read_sql_table`, et je compte les lignes avec une requête `SELECT COUNT(*)` : il y en a bien 101.
- **Transform** : tout se fait en SQL. Je crée la table `avis_film_fr_sample_transform` avec `CREATE TABLE ... AS SELECT Id, review ... WHERE review IS NOT NULL`. J'obtiens 99 lignes et 2 colonnes, comme avec l'ETL.

Remarque : la méthode `engine.table_names()` donnée dans le sujet n'existe plus depuis SQLAlchemy 2.0. J'utilise `inspect(engine).get_table_names()` à la place.

**ETL ou ELT ?** Avec l'ETL, je transforme les données en Python avant de les écrire dans la destination. Avec l'ELT, je charge d'abord les données brutes dans la base, puis je fais la transformation directement dans la base en SQL. J'arrive au même résultat dans les deux cas, mais avec l'ELT je garde aussi la table brute, ce qui me permet de refaire une autre transformation plus tard sans relire le CSV.

### Partie 4.1 : CSV ou parquet ? (`parquet_files.py`)

Je duplique le DataFrame 10 000 fois avec `pd.concat`, ce qui donne 1 010 000 lignes. Je l'écris puis je le relis en CSV et en parquet, en mesurant le temps avec `time.perf_counter()` et la taille des fichiers avec `os.path.getsize`.

Ce que j'observe :
- **Écriture** : le fichier parquet s'écrit plus vite que le CSV. L'écart dépend de la machine et de la version de pandas : il est beaucoup plus grand avec pandas 3, qui stocke déjà le texte au format Arrow, celui qu'utilise le parquet.
- **Lecture** : la lecture du parquet est aussi nettement plus rapide, plusieurs fois plus rapide que celle du CSV.
- **Taille** : le CSV fait environ 530 Mo, le fichier parquet moins de 1 Mo.

Le parquet stocke les données par colonne et les compresse, alors que le CSV écrit tout en texte, ligne par ligne. Ici l'écart de taille est énorme parce que ce sont les mêmes 101 lignes répétées 10 000 fois : le parquet repère les valeurs répétées et ne les stocke qu'une fois. Sur des données réelles sans doublons, le gain serait plus petit, mais le parquet resterait plus léger et plus rapide.

Les fichiers générés vont dans `output/`, que je ne pousse pas sur le repo vu la taille du CSV.

### Partie 4.2 : JSON imbriqué (`nested_json_files.py`)

Le fichier a trois niveaux d'imbrication : école, puis niveau, puis une liste de matières, chacune avec un enseignant (`nom`, `prenom`, `email`). Je parcours ces niveaux avec `.items()` et je construis une liste de listes, que je transforme en DataFrame avec `pd.DataFrame` avant de nommer les colonnes : `ecole`, `niveau`, `matiere`, `enseignant` et `mail_enseignant`.

Pour certaines matières, l'enseignant est vide (`{}`). J'utilise `.get()` avec `""` comme valeur par défaut pour remplir les informations manquantes avec une chaîne vide, sans faire de `if`. Pour le nom de l'enseignant, je mets le prénom et le nom ensemble. J'obtiens un tableau de 25 lignes et 5 colonnes, dont 11 matières sans enseignant renseigné.

### Partie 5 : Logging (`logging_manipulation.py`)

J'ai repris les fonctions `extract` et `transform` en y ajoutant des logs :
- **INFO** pour chaque étape de la transformation ;
- **DEBUG** pour la dimension du DataFrame avant et après le filtre ;
- **ERROR** dans `extract`, avec un `try/except FileNotFoundError` quand le fichier n'existe pas (testé avec `data/avis_film_en_sample.csv`) ;
- **WARNING** quand la colonne `Id` est absente. Dans ce cas, je crée la colonne à la volée et je relance `transform`. J'ai testé avec le fichier `data/avis_film_fr_sample_without_id.csv`, que je génère en supprimant la colonne `Id`.

Ce que j'observe :
- Au niveau **DEBUG**, les quatre niveaux de logs s'affichent.
- Au niveau **INFO**, les logs de debug (les dimensions) disparaissent : seuls INFO, WARNING et ERROR restent. C'est pratique pour avoir beaucoup de détails pendant le développement et moins de bruit en production.
- Avec l'argument `filename`, les logs ne s'affichent plus dans la console et sont écrits dans `monitoring_pipeline.log`. J'y ai ajouté la date et l'heure de chaque message.

Remarque : `logging.basicConfig` ne s'applique qu'une seule fois par exécution. Pour changer de niveau ou passer au fichier dans le même script, j'utilise `force=True`.

### Partie 6.1 : tests de bout en bout (`end_to_end_testing.py`)

J'applique `extract`, `transform` et `load` sur le fichier d'exemple, puis je relis le fichier écrit. `equals()` renvoie `True` : aucune donnée ne s'est perdue au moment du load.

Je prépare ensuite trois jeux de test à partir du fichier d'exemple, et je vérifie le comportement de l'ETL sur chacun :

| Jeu de test | Comportement observé |
|---|---|
| `data/no_data.csv` (aucune ligne) | L'ETL fonctionne et produit un fichier vide avec les colonnes `Id` et `review`. |
| `data/no_missing_values.csv` (aucune valeur manquante) | Aucune ligne n'est supprimée : 99 lignes en entrée, 99 en sortie. |
| `data/no_review_column.csv` (sans colonne `review`) | L'ETL s'arrête avec une `KeyError`, ce qui est le comportement attendu : il ne produit pas de fichier faux. |

### Partie 6.2 : assert et isinstance (`assertion.py`)

Je vérifie que le DataFrame transformé a 2 colonnes et qu'il est bien de type `pd.DataFrame` avec `isinstance`, puis je combine ces deux vérifications avec `assert` : aucune erreur n'est levée. Quand je teste avec `assert` s'il est de type `str`, la condition est fausse et une `AssertionError` est levée avec mon message.

### Partie 6.3 : pytest (`test_etl.py`)

Mes tests :
- les exemples du sujet (sommes d'entiers et fixture `data_list`) ;
- un test qui vérifie que `transform` renvoie un DataFrame avec moins de colonnes qu'au départ ;
- une fixture `donnees_transformees` avec les données extraites et transformées, et un test qui vérifie que la colonne `review` ne contient aucune valeur nulle.

En lançant `pytest` à la racine du repo, les 6 tests passent.

Remarque : dans l'exemple de fixture du sujet, les tests utilisent `my_list`, qui n'existe qu'à l'intérieur de la fixture, ce qui provoque une `NameError`. J'utilise directement la fixture `data_list`, passée en paramètre des tests.

---

### Fichiers générés

Les scripts recréent ces fichiers à chaque exécution, donc je ne les pousse pas sur le repo :
- le dossier `output/` ;
- la base `data_warehouse.sqlite` ;
- le fichier `monitoring_pipeline.log` ;
- les fichiers de test créés dans `data/` : `no_data.csv`, `no_missing_values.csv`, `no_review_column.csv` et `avis_film_fr_sample_without_id.csv`.
