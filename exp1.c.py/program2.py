import pandas as pd
df=pd.read_excel(
    "students.xlsx",
    sheet_name="Student Data"
)
print("Data read from Students.xlsx file")
print(df)