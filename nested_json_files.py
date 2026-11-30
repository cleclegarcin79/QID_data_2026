import json
import pandas as pd

## Partie 4.2.1
with open("data/ecoles_par_niveau.json", encoding="utf-8") as f:
    json_file = json.load(f)

rows = []

for ecole, niveaux in json_file.items():
    for niveau, cours in niveaux.items():
        for c in cours:
            enseignant = c.get("enseignant", {})
            nom = f"{enseignant.get('prenom', '')} {enseignant.get('nom', '')}".strip()
            rows.append([
                ecole,
                niveau,
                c.get("matiere", ""),
                nom,
                enseignant.get("email", ""),
            ])

dataframe = pd.DataFrame(rows)
dataframe.columns = ["ecole", "niveau", "matiere", "nom_enseignant", "mail_enseignant"]
print(dataframe)