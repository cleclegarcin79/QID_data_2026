"""
TD2 - Partie 4.2 : transformer un JSON imbriqué en DataFrame
"""
import json

import pandas as pd

# Lire le fichier JSON (encoding utf-8 pour les accents, nécessaire sous Windows)
with open("data/ecoles_par_niveau.json", encoding="utf-8") as f:
    json_file = json.load(f)

# Structure du fichier :
# { école : { niveau : [ { "matiere": ..., "enseignant": { "nom", "prenom", "email" } } ] } }
# -> on parcourt les trois niveaux d'imbrication avec .items() et on construit une liste de listes
lignes = []
for ecole, niveaux in json_file.items():
    for niveau, cours in niveaux.items():
        for c in cours:
            enseignant = c.get("enseignant", {})   # {} si la clé "enseignant" n'existe pas
            nom_complet = f"{enseignant.get('prenom', '')} {enseignant.get('nom', '')}".strip()
            lignes.append([
                ecole,
                niveau,
                c.get("matiere", ""),
                nom_complet,                  # "" si l'enseignant n'est pas renseigné
                enseignant.get("email", ""),  # "" si le mail n'est pas renseigné
            ])

dataframe = pd.DataFrame(lignes)
dataframe.columns = ["ecole", "niveau", "matiere", "enseignant", "mail_enseignant"]

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)
print(dataframe)
print("\nDimension :", dataframe.shape)
print("Matières sans enseignant renseigné :", (dataframe["enseignant"] == "").sum())
