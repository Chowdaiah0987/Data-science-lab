import pandas as pd
import matplotlib.pyplot as plt
data = {
    'Python': [72, 85, 90, 78],
    'Java': [80, 75, 88, 82],
    'C++': [76, 90, 84, 92]
}
df = pd.DataFrame(
    data,
    index=['Student1', 'Student2', 'Student3', 'Student4']
)
print("DataFrame:")
print(df)
df.plot(
    kind='bar',
    stacked=True,
    figsize=(8, 5)
)
plt.title("Stacked Bar Plot of Student Marks")
plt.xlabel("Students")
plt.ylabel("Total Marks")
plt.xticks(rotation=0)
plt.legend(title="Subjects")
plt.tight_layout()
plt.show()