import pandas as pd
Student_data = {
    "Roll No": [101, 102, 103, 104],
    "Name": ["Anusha", "Babitha", "Charitha", "Deepika"],
    "Department": ["IT", "IT", "CSE", "ECE"],
    "Marks": [89, 92, 88, 85]
}
df = pd.DataFrame(Student_data)
df.to_excel("students.xlsx",sheet_name="Student Data", index=False)
print("Data Successfully written to Students.xlsx file")