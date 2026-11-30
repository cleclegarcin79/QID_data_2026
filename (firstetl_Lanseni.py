import pandas as pd 
import os
data=pd.read_csv("avis_film_fr_sample.csv",delimiter=";")
print(data.head(10))
print(data.shape)
data=data.loc[data["review"].notna()]
data=data.loc[:,["Id","review"]]

os.makedirs("output", exist_ok=True)
data.to_csv("output/avis_film_fr_filtered.csv", sep=";",index=False)



def extract(file_path,delimiter=";"):
    data= pd.read_csv(file_path, sep=delimiter)
    return data

