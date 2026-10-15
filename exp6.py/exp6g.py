import pandas as pd
dates = pd.to_datetime([
    '2027-03-05',
    '2027-04-12',
    '2027-05-18',
    '2027-06-25'
])

sales = pd.Series(
    [1200, 1700, 2100, 2600],
    index=dates
)
print("Original Series:")
print(sales)
period_series = sales.to_period('M')
print("\nSeries converted to Monthly Periods:")
print(period_series)
df = pd.DataFrame(
    {
        'Sales': [1200, 1700, 2100, 2600],
        'Profit': [250, 350, 450, 600]
    },
    index=dates
)
print("\nOriginal DataFrame:")
print(df)
period_df = df.to_period('M')
print("\nDataFrame converted to Monthly Periods:")
print(period_df)