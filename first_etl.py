import os
import pandas as pd


###fonction extract : charger un fichier dans un DataFrame
def extract(chemin, delimiter):
    df = pd.read_csv(chemin, sep=delimiter)
    return df


###fonction transform : supprimer les lignes sans commentaire, garder Id et review
def transform(df):
    df = df.loc[df["review"].notna()]
    df = df.loc[:, ["Id", "review"]]
    return df


###fonction load : ecrire un DataFrame en csv dans le dossier output
def load(df, nom_fichier):
    if not os.path.exists("output"):
        os.makedirs("output")
    df.to_csv(os.path.join("output", nom_fichier), sep=";", index=False)


###le code ci-dessous ne s'execute que si on lance directement ce script
###(pas lors d'un import depuis un autre fichier)
if __name__ == "__main__":
    df = extract("data/avis_film_fr_sample.csv", ";")
    df = transform(df)
    load(df, "avis_film_fr_sample_transform.csv")
    print(df.shape)
