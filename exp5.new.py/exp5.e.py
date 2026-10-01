import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
data = {
    'Department': ['CSE','CSE','ECE','ECE','EEE','EEE'],
    'Marks': [82, 91, 68, 78, 64, 85]
}
df = pd.DataFrame(data)
print("Data:")
print(df)
plt.figure(figsize=(8, 5))
sns.boxplot(x='Department', y='Marks', data=df)
plt.title("Marks Distribution by Department")
plt.xlabel("Department")
plt.ylabel("Marks")
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()