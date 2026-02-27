# src/process.py
import pandas as pd

df = pd.read_csv("data/data_anavid/data_anavid.csv")  # remplace file.csv par ton vrai fichier
df["box0"] = df["box0"] * 2
df.to_csv("data/data_processed.csv", index=False)
