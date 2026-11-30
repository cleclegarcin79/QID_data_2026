
import pandas as pd
import os

from first_etl import extract, transform, load

os.chdir(os.path.dirname(os.path.abspath(__file__)))


if __name__ == "__main__":

    # Question 1 - Test du fichier original
    print("\n--- TEST DU FICHIER ORIGINAL ---")

    df = extract("data/avis_film_fr_sample.csv", ";")

    df_transform = transform(df)

    load(df_transform, "avis_film_fr_sample_transform.csv")

    df_output = extract(
        "output/avis_film_fr_sample_transform.csv", ";"
    )

    print("DataFrames identiques :",
          df_transform.reset_index(drop=True).equals(df_output))


    # Question 2.a - Fichier sans aucune ligne
    df_no_data = df.head(0)

    df_no_data.to_csv(
        "data/no_data.csv",
        sep=";",
        index=False
    )


    # Question 2.b - Fichier sans valeurs manquantes
    df_no_missing = df.dropna()

    df_no_missing.to_csv(
        "data/no_missing_values.csv",
        sep=";",
        index=False
    )


    # Question 2.c - Fichier sans colonne review
    df_no_review = df.drop(columns=["review"])

    df_no_review.to_csv(
        "data/no_review_column.csv",
        sep=";",
        index=False
    )


    # Question 3 - Test du fichier sans données
    print("\n--- TEST SANS DONNEES ---")

    df = extract("data/no_data.csv", ";")

    df_transform = transform(df)

    load(df_transform, "no_data_transform.csv")

    print("Dimension :", df_transform.shape)

    print("DataFrame vide :", df_transform.empty)


    # Test du fichier sans valeurs manquantes
    print("\n--- TEST SANS VALEURS MANQUANTES ---")

    df = extract("data/no_missing_values.csv", ";")

    df_transform = transform(df)

    load(df_transform, "no_missing_values_transform.csv")

    print("Nombre de lignes avant :", df.shape[0])

    print("Nombre de lignes après :", df_transform.shape[0])

    print("Même nombre de lignes :",
          df.shape[0] == df_transform.shape[0])


    # Test du fichier sans colonne review
    print("\n--- TEST SANS COLONNE REVIEW ---")

    df = extract("data/no_review_column.csv", ";")

    try:

        df_transform = transform(df)

        load(df_transform, "no_review_column_transform.csv")

    except KeyError as e:

        print("Erreur attendue :", e)


    print("\nFin des tests de bout en bout")
