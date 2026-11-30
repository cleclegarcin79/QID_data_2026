# TD2 - Partie 4.2 : JSON imbriqué -> DataFrame
import json
import pandas as pd

with open("data/ecoles_par_niveau.json", encoding="utf-8") as f:
    json_file = json.load(f)

# Aperçu de la structure (utile pour comprendre l'imbrication)
print(json.dumps(json_file, ensure_ascii=False, indent=2)[:800])

# Structure supposée : { école : { niveau : { matière : { "nom": ..., "mail": ... } } } }
# Si tes clés s'appellent autrement (ex. "enseignant", "email"), adapte les .get() ci-dessous.
lignes = []
for ecole, niveaux in json_file.items():
    for niveau, matieres in (niveaux or {}).items():
        for matiere, enseignant in (matieres or {}).items():
            enseignant = enseignant or {}
            lignes.append([
                ecole,
                niveau,
                matiere,
                enseignant.get("nom", ""),
                enseignant.get("mail", ""),
            ])

df = pd.DataFrame(lignes)
df.columns = ["ecole", "niveau", "matiere", "nom_enseignant", "mail_enseignant"]
df = df.fillna("")          # informations manquantes -> chaîne vide
print(df)
