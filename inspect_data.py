import pandas as pd

df = pd.read_csv("data/orders_raw.csv")

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

print(df.isna().sum())
print("Duplicates:", df.duplicated().sum())
print(df["region"].unique())
print(df["category"].unique())