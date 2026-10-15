import pandas as pd
# Generate a DatetimeIndex with 7 dates
date_index = pd.date_range(
    start='2026-02-10',
    periods=7,
    freq='D'
)
# Display the DatetimeIndex
print("Generated DatetimeIndex:")
print(date_index)