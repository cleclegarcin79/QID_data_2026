"""
TD2 - Partie 6.1 : tests de bout en bout de l'ETL de first_etl.py
"""
import os

from first_etl import extract, transform, load

SAMPLE = "data/avis_film_fr_sample.csv"


def run_etl(input_path, output_name):
    """Applique extract -> transform -> load, puis relit le fichier chargé.
    Renvoie le DataFrame transformé et le DataFrame relu depuis output/."""
    data = extract(input_path, ";")
    data_transform = transform(data)
    load(data_transform, output_name)
    data_loaded = extract(os.path.join("output", output_name), ";")
    return data, data_transform, data_loaded


if __name__ == "__main__":

    # --------------------------------------------------------------
    # 1. ETL complet + vérification qu'aucune donnée ne s'est perdue au load
    # --------------------------------------------------------------
    print("=== 1. ETL sur le fichier d'exemple ===")
    data, data_transform, data_loaded = run_etl(SAMPLE, "avis_film_fr_sample_transform.csv")
    print("Dimension transformée :", data_transform.shape)
    print("Fichier chargé identique au DataFrame transformé :", data_loaded.equals(data_transform))

    # --------------------------------------------------------------
    # 2. Préparer les trois jeux de données de test
    # --------------------------------------------------------------
    df = extract(SAMPLE, ";")
    df.iloc[0:0].to_csv("data/no_data.csv", sep=";", index=False)                    # (a) aucune ligne
    df.dropna().to_csv("data/no_missing_values.csv", sep=";", index=False)           # (b) aucune valeur manquante
    df.drop(columns="review").to_csv("data/no_review_column.csv", sep=";", index=False)  # (c) sans colonne review

    # --------------------------------------------------------------
    # 3. Exécuter l'ETL sur les 3 jeux et vérifier le comportement attendu
    # --------------------------------------------------------------
    # (a) Aucune ligne : l'ETL doit fonctionner et produire un fichier vide avec les colonnes Id et review
    print("\n=== 3.(a) no_data.csv ===")
    data, data_transform, data_loaded = run_etl("data/no_data.csv", "no_data_transform.csv")
    print("Dimension transformée :", data_transform.shape, "(attendu : 0 ligne, 2 colonnes)")
    print("Colonnes :", list(data_transform.columns))
    print("Fichier chargé identique :", data_loaded.equals(data_transform))

    # (b) Aucune valeur manquante : aucune ligne ne doit être supprimée
    print("\n=== 3.(b) no_missing_values.csv ===")
    data, data_transform, data_loaded = run_etl("data/no_missing_values.csv", "no_missing_values_transform.csv")
    print("Lignes en entrée :", len(data), "| lignes après transform :", len(data_transform),
          "(attendu : le même nombre)")
    print("Fichier chargé identique :", data_loaded.equals(data_transform))

    # (c) Sans colonne review : la transformation est impossible, l'ETL doit s'arrêter avec une erreur
    print("\n=== 3.(c) no_review_column.csv ===")
    try:
        run_etl("data/no_review_column.csv", "no_review_column_transform.csv")
        print("Problème : l'ETL aurait dû échouer")
    except KeyError as erreur:
        print(f"Comportement attendu : l'ETL s'arrête car la colonne {erreur} est absente")
