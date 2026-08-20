import pandas as pd

excel_file = pd.ExcelFile("College_data.xlsx")

excel_data = {
    "Sheet Names": excel_file.sheet_names,
    "courses": pd.read_excel(excel_file, sheet_name="Course Data"),
}

print("Available Sheets:")
print(excel_data["Sheet Names"])

print("\nCourse sheet:")
print(excel_data["courses"])