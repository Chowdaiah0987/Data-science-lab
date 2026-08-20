import pandas as pd
student_data = {
    "Roll No":[101,102,103,104],    
    "Name":["Anusha","Babitha","Charitha","Deepika"],
    "Department":["IT","IT","CSE","ECE"],
    "percentage":[89,92,88,85]
}
course_data = {
    "course_id":["c101","c102","c104"],
    "course_name":["Python","Java","Data Science"],
    "credits":[3,4,3]
}
Student_df = pd.DataFrame(student_data)
Course_df = pd.DataFrame(course_data)
with pd.ExcelWriter("College_data.xlsx", engine='xlsxwriter') as writer:
    Student_df.to_excel(writer, sheet_name="Student Data", index=False)
    Course_df.to_excel(writer, sheet_name="Course Data", index=False)
    print("Data Successfully written to College_data.xlsx file")