import pandas as pd

# Create a monthly Period
p = pd.Period('2027-04', freq='M')

print("Original Period:")
print(p)

# Add integers to the period
print("\nAfter adding 3:")
print(p + 3)

print("\nAfter adding 7:")
print(p + 7)

# Subtract integers from the period
print("\nAfter subtracting 2:")
print(p - 2)

print("\nAfter subtracting 5:")
print(p - 5)

# Create a range of monthly periods
periods = pd.period_range(
    start='2027-04',
    periods=8,
    freq='M'
)

print("\nRange of Periods:")
print(periods)