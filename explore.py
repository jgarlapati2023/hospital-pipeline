import pandas as pd

df = pd.read_csv("hospitals.csv", dtype=str)
print(df.shape)
print(df.isna().sum())
print(df["Hospital overall rating"].value_counts())