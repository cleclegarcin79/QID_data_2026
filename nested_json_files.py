import json

import pandas as pd

with open("data/ecoles_par_niveau.json", encoding="utf-8") as f:
    json_file = json.load(f)


rows = []
for ecole, niveaux in json_file.items():
    for niveau, cours in niveaux.items():
        for c in cours:
            enseignant = c.get("enseignant", {})
            nom_complet = f"{enseignant.get('prenom', '')} {enseignant.get('nom', '')}".strip()
            rows.append([
                ecole,
                niveau,
                c.get("matiere", ""),
                nom_complet,
                enseignant.get("email", ""),
            ])

dataframe = pd.DataFrame(rows)
dataframe.columns = ["ecole", "niveau", "matiere", "enseignant", "email"]

print(dataframe)
