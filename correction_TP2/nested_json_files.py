# Import des librairies
import json
import pandas as pd

# Lecture du fichier et conversion en Python (decoding)
with open('data/ecoles_par_niveau.json') as f:
    json_file = json.load(f)


teachers = []    
# Parcours de l'ensemble des écoles
for school_name, level in json_file.items():
    # Parcours de l'ensemble des classes
    for level_name, subjects in level.items():
        # Parcours de l'ensemble des matières
        for subject_desc in subjects:
            # Construction d'une liste de liste
            teachers.append([
                school_name,
                level_name,
                subject_desc.get('matiere', ''),
                subject_desc.get('enseignant').get('nom', ''),
                subject_desc.get('enseignant').get('email', '')
            ])

# Conversion en DataFrame
teachers_df = pd.DataFrame(teachers)

# Nommage des colonnes
teachers_df.columns = ["ecole", 
                       "niveau", 
                       "matiere", 
                       "nom_enseignant", 
                       "email_enseignant"]

# S'assurer que le DataFrame est correct
teachers_df.head()
