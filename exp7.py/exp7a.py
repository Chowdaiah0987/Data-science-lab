import pandas as pd
data = {
    'Name': ['Vikram', 'Ananya', 'Karthik', 'Meena', 'Rohan', 'Divya', 'Sneha', 'Arjun'],
    'Department': ['CSE', 'ECE', 'CSE', 'ECE', 'CSE', 'ECE', 'CSE', 'ECE'],
    'Year': [2, 3, 2, 3, 3, 2, 3, 2],
    'Marks': [82, 91, 76, 89, 94, 73, 87, 79]
}
df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)
print("\n1. Group by Department:")
group1 = df.groupby('Department')
for name, group in group1:
    print("\nDepartment:", name)
    print(group)
print("\nAverage Marks by Department:")
print(df.groupby('Department')['Marks'].mean())
print("\n2. Group by Department and Year:")
group2 = df.groupby(['Department', 'Year'])
for name, group in group2:
    print("\nGroup:", name)
    print(group)
print("\nAverage Marks by Department and Year:")
print(df.groupby(['Department', 'Year'])['Marks'].mean())