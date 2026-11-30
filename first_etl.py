import pandas as pd
import os

## Partie 2.3.2
def extract(path, delimiter=";"):
    return pd.read_csv(path, delimiter=delimiter)

def transform(df):
    df = df.loc[df["review"].notna(), :]
    df = df.loc[:, ["Id", "review"]]
    return df

def load(df, filename):
    os.makedirs("output", exist_ok=True)
    df.to_csv(os.path.join("output", filename), sep=";", index=False)

if __name__ == "__main__":
    ### Partie 2.1 : Extract
    df = pd.read_csv("data/avis_film_fr_sample.csv", delimiter=";")
    print(df.head(10))

    ### Partie 2.2 : Transform
    print(df.shape)

    df_t = df.loc[df["review"].notna(), :]
    df_t = df_t.loc[:, ["Id", "review"]]
    print(df_t.shape)

    ### Partie 2.3 : Load
    ## Partie 2.3.1
    # Créer le dossier output s'il n'existe pas
    os.makedirs("output", exist_ok=True)

    # Écrire le fichier
    df_t.to_csv("output/avis_film_fr_sample_transform.csv", sep=";", index=False)

    ## Partie 2.3.2
    data = extract("data/avis_film_fr_sample.csv")
    data_t = transform(data)
    load(data_t, "avis_film_fr_sample_transform.csv")
    print("ETL terminé :", data_t.shape)