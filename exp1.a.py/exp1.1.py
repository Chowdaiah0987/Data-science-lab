import pandas as pd
url = "https://raw.githubusercontent.com/Opensourcefordatascience/Data-sets/master/blood_pressure.csv"
df = pd.read_csv(url)
print("First five rows of the dataset:")
print(df.head())
print("\nDataset Information:")
print(df.info())
print("\nNumber of rows and columns:")
print(df.shape)