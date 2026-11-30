import os
import pandas as pd


def extract(path, delimiter=";"):
    """E : charge un fichier CSV dans un DataFrame."""
    return pd.read_csv(path, delimiter=delimiter)


def transform(df):
    """T : supprime les lignes sans commentaire, garde Id et review."""
    df = df.loc[df["review"].notna(), :]
    df = df.loc[:, ["Id", "review"]]
    return df


def load(df, filename):
    """L : écrit le DataFrame en CSV dans le dossier output."""
    os.makedirs("output", exist_ok=True)
    df.to_csv(os.path.join("output", filename), sep=";", index=False)


if __name__ == "__main__":
    # --- 2.1 Extract ---
    df = extract("data/avis_film_fr_sample.csv")
    print(df.head(10))

    # --- 2.2 Transform ---
    print("Dimension avant :", df.shape)
    df_t = transform(df)
    print("Dimension après :", df_t.shape)

    # --- 2.3 Load ---
    load(df_t, "avis_film_fr_sample_transform.csv")
