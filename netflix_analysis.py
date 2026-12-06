import pandas as pd
import pandas as pd  # type: ignore[reportMissingModuleSource]
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv('netflix_titles.csv')

print(df.head())
print("dataset shape:", df.shape)

print("\ndataset Information:")
df.info()

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate rows:")
print(df.duplicated().sum())

#data cleaning
df["director"] = df["director"].fillna("not available")
df["cast"] = df["cast"].fillna("not available") 
df["country"] = df["country"].fillna("not available")
df["rating"] = df["rating"].fillna("not Rated")

#check missing value again
print("\nMissing values after cleaning:")
print(df.isnull().sum())

#check dataset shape
print("\nDataset shape:")
print(df.shape)

