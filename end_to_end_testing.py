"""Partie 6.1 : tests de bout en bout."""
from first_etl import extract, load, transform


def pipeline(source, sortie):
    attendu = transform(extract(source))
    chemin = load(attendu, sortie)
    relu = extract(chemin, delimiter=";")
    # L'index n'est pas écrit dans le CSV : on le réinitialise avant de comparer
    assert relu.equals(attendu.reset_index(drop=True)), "Données différentes après load"
    return relu


df = extract("data/avis_film_fr_sample.csv")
pipeline("data/avis_film_fr_sample.csv", "avis_film_fr_sample_transform.csv")
print("Cas nominal : OK")

# Les trois jeux de test
df.head(0).to_csv("data/no_data.csv", sep=";", index=False)
df.dropna().to_csv("data/no_missing_values.csv", sep=";", index=False)
df.drop(columns="review").to_csv("data/no_review_column.csv", sep=";", index=False)

resultat = pipeline("data/no_data.csv", "no_data_transform.csv")
assert resultat.empty and list(resultat.columns) == ["Id", "review"]
print("Aucune ligne : OK (résultat vide avec les 2 colonnes)")

resultat = pipeline("data/no_missing_values.csv", "no_missing_values_transform.csv")
assert len(resultat) == len(extract("data/no_missing_values.csv"))
print("Aucune valeur manquante : OK (aucune ligne perdue)")

try:
    pipeline("data/no_review_column.csv", "no_review_transform.csv")
except KeyError as erreur:
    print("Sans colonne review : OK (KeyError attendue)", erreur)
else:
    raise AssertionError("Une KeyError était attendue")
