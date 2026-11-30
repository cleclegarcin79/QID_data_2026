
import pandas as pd
import os

# Se placer dans le dossier du script Python
os.chdir(os.path.dirname(os.path.abspath(__file__)))

pd.set_option("display.max_columns", None)


# 2.1 - Extract
def extract(path, delimiter):
    df = pd.read_csv(path, delimiter=delimiter)

    print("Les 5 premières lignes :")
    print(df.head())

    print("Les 10 premières lignes :")
    print(df.head(10))

    return df


# 2.2 - Transform
def transform(df):
    print("Dimension initiale :", df.shape)

    # Supprimer les lignes sans commentaire
    df = df.loc[df["review"].notna(), :]

    # Garder uniquement Id et review
    df = df.loc[:, ["Id", "review"]]

    print("Dimension après transformation :", df.shape)

    return df


# 2.3 - Load
def load(df, filename):
    os.makedirs("output", exist_ok=True)

    df.to_csv("output/" + filename, sep=";", index=False)

    print("Exportation réussie")


# 2.3.2 - Exécution de l'ETL
if __name__ == "__main__":

    # Extract
    df = extract("data/avis_film_fr_sample.csv", ";")

    # Transform
    df_transform = transform(df)

    # Load
    load(df_transform, "avis_film_fr_sample_transform.csv")
