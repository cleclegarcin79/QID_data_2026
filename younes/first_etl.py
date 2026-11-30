import pandas as pd

file = pd.read_csv("data/avis_film_fr_sample.csv", sep=";")
pd.set_option("display.max_columns", None)
print(file.head(10))

#2.2
import os

pd.set_option("display.max_columns", None)


# 2.3.2 - fonctions de l'ETL
def extract(path, delimiter):
    return pd.read_csv(path, sep=delimiter)


def transform(df):
    # on garde les lignes qui ont un commentaire, et seulement les colonnes Id et review
    return df.loc[df["review"].notna(), ["Id", "review"]]


def load(df, file_name):
    os.makedirs("younes/output", exist_ok=True)
    df.to_csv(os.path.join("younes/output", file_name), sep=";", index=False)


if __name__ == "__main__":
    # 2.1 - Extract
    file = pd.read_csv("data/avis_film_fr_sample.csv", sep=";")
    print(file.head(10))

    # 2.2 - Transform
    print("Dimension avant :", file.shape)
    file_transform = file.loc[file["review"].notna(), ["Id", "review"]]
    print("Dimension après :", file_transform.shape)

    # 2.3.1 - Load
    os.makedirs("younes/output", exist_ok=True)
    file_transform.to_csv("younes/output/avis_film_fr_sample_transform.csv", sep=";", index=False)

    # 2.3.2 - premier ETL avec les fonctions
    df = extract("data/avis_film_fr_sample.csv", ";")
    df = transform(df)
    load(df, "avis_film_fr_sample_transform.csv")
    print("ETL terminé :", df.shape)