import pandas as pd
df1 = pd.DataFrame(
    {
        'Name': ['Rahul', 'Priya', 'Vijay'],
        'Marks': [75, None, 92],
        'Grade': ['B', 'A', None]
    },
    index=[201, 202, 203]
)
df2 = pd.DataFrame(
    {
        'Name': ['Rahul', 'Priya', 'Anjali'],
        'Marks': [80, 85, 89],
        'Grade': [None, 'A', 'B']
    },
    index=[201, 202, 204]
)
print("First DataFrame:")
print(df1)
print("\nSecond DataFrame:")
print(df2)
merged = pd.merge(
    df1,
    df2,
    left_index=True,
    right_index=True,
    how='outer',
    suffixes=('_DF1', '_DF2')
)
print("\nMerged DataFrame:")
print(merged)
combined = df1.combine_first(df2)
print("\nDataFrame after combine_first():")
print(combined)