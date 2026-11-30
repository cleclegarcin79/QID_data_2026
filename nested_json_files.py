"""Partie 4.2 : JSON imbriqué.

Structure : {école: {niveau: [{"matiere": ..., "enseignant": {"nom", "prenom", "email"}}]}}
"""
import json

import pandas as pd

with open("data/ecoles_par_niveau.json", encoding="utf-8") as f:
    ecoles = json.load(f)

lignes = [
    [ecole, niveau, cours.get("matiere", ""),
     cours.get("enseignant", {}).get("nom", ""),
     cours.get("enseignant", {}).get("email", "")]
    for ecole, niveaux in ecoles.items()
    for niveau, liste_cours in niveaux.items()
    for cours in liste_cours
]

df = pd.DataFrame(lignes, columns=["ecole", "niveau", "matiere", "enseignant", "mail"])
print(df)
