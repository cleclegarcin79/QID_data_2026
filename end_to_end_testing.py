import os
import pandas as pd
from first_etl import extract, transform, load


###fonction qui execute l'ETL complet puis relit le fichier charge
###et verifie avec equals() qu'aucune donnee n'a ete perdue au chargement
def tester_etl(chemin_source, nom_fichier_sortie):
    df = extract(chemin_source, ";")
    df_transform = transform(df)
    load(df_transform, nom_fichier_sortie)

    df_charge = extract(os.path.join("output", nom_fichier_sortie), ";")

    ### reset_index : le filtre de transform laisse des "trous" dans l'index
    ### alors que le fichier relu a un index 0..n-1 -> sans reset, equals renvoie False
    df_transform = df_transform.reset_index(drop=True)
    egaux = df_charge.equals(df_transform)
    print(f"{chemin_source} -> dimension {df_charge.shape}, equals : {egaux}")
    return df_transform, df_charge, egaux


###question 1 : ETL sur le fichier sample + verification avec equals
print("===== Question 1 =====")
df_transform, df_charge, egaux = tester_etl("data/avis_film_fr_sample.csv", "avis_film_fr_sample_transform.csv")
assert egaux


###question 2 : preparation des 3 jeux de donnees de test
df_sample = pd.read_csv("data/avis_film_fr_sample.csv", sep=";")

### (a) aucune ligne (on garde seulement les en-tetes)
df_sample.head(0).to_csv("data/no_data.csv", sep=";", index=False)

### (b) aucune valeur manquante
df_sample.dropna().to_csv("data/no_missing_values.csv", sep=";", index=False)

### (c) sans la colonne review
df_sample.drop(columns=["review"]).to_csv("data/no_review_column.csv", sep=";", index=False)


###question 3 : execution de l'ETL sur les 3 jeux de donnees
print("===== Question 3 =====")

### (a) aucune ligne : comportement attendu -> pas d'erreur, un fichier vide
### avec les colonnes Id et review
df_transform, df_charge, egaux = tester_etl("data/no_data.csv", "no_data_transform.csv")
assert egaux
assert df_charge.shape == (0, 2)
assert list(df_charge.columns) == ["Id", "review"]

### (b) aucune valeur manquante : comportement attendu -> aucune ligne supprimee
df_transform, df_charge, egaux = tester_etl("data/no_missing_values.csv", "no_missing_values_transform.csv")
assert egaux
assert len(df_charge) == len(pd.read_csv("data/no_missing_values.csv", sep=";"))

### (c) sans colonne review : comportement attendu -> transform leve une KeyError
try:
    tester_etl("data/no_review_column.csv", "no_review_column_transform.csv")
    print("data/no_review_column.csv -> ERREUR : aucune exception levee")
except KeyError as e:
    print(f"data/no_review_column.csv -> KeyError attendue : {e}")
