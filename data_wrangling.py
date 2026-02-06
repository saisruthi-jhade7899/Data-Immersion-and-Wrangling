import pandas as pd

df = pd.read_csv("Data Dictionary.csv")

print(df.head())
print(df.info())
print(df.isnull().sum())
print(df.duplicated().sum())
print(df.describe())

# Cleaning
df = df.drop_duplicates()
df = df.fillna(0)

# Save cleaned data
df.to_csv("cleaned_data.csv", index=False)
print("Cleaned file saved successfully")