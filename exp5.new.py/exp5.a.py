import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
url = "https://raw.githubusercontent.com/selva86/datasets/master/student_scores.csv"
df = pd.read_csv(url)
print("First Five Records:")
print(df.head())
print("\nDataset Information:")
print(df.info())
print("\nStatistical Summary:")
print(df.describe())
# Line Plot
plt.figure(figsize=(8, 5))
plt.plot(df.index, df["Hours"], label="Hours")
plt.plot(df.index, df["Scores"], label="Scores")
plt.xlabel("Sample Index")
plt.ylabel("Values")
plt.title("Hours and Scores")
plt.legend()
plt.grid()
plt.show()
# Scatter Plot
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="Hours", y="Scores")
plt.title("Hours vs Scores")
plt.xlabel("Hours")
plt.ylabel("Scores")
plt.show()
# Histogram
plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="Scores", kde=True)
plt.title("Distribution of Scores")
plt.xlabel("Scores")
plt.ylabel("Frequency")
plt.show()
# Box Plot
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, y="Scores")
plt.title("Scores Distribution")
plt.ylabel("Scores")
plt.show()
# Pair Plot
sns.pairplot(df)
plt.show()