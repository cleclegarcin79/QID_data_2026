# TD2 - Partie 4.2 : JSON imbriqué -> DataFrame
# Structure du fichier :
# { école : { niveau : [ { "matiere": ..., "enseignant": { "nom", "prenom", "email" } } ] } }
import json
import pandas as pd

with open("data/ecoles_par_niveau.json", encoding="utf-8") as f:
    json_file = json.load(f)

lignes = []
for ecole, niveaux in json_file.items():                  # .items() : (clé, valeur)
    for niveau, cours in niveaux.items():
        for c in cours:                                     # liste de matières
            enseignant = c.get("enseignant") or {}          # {} si absent ou vide
            nom_complet = f'{enseignant.get("prenom", "")} {enseignant.get("nom", "")}'.strip()
            lignes.append([
                ecole,
                niveau,
                c.get("matiere", ""),
                nom_complet,                                # "" si aucun enseignant
                enseignant.get("email", ""),
            ])

df = pd.DataFrame(lignes)
df.columns = ["ecole", "niveau", "matiere", "nom_enseignant", "mail_enseignant"]
print(df.to_string())
print("Dimension :", df.shape)