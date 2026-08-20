import sqlite3
import pandas as pd
conn = sqlite3.connect("Student.db")
cursor = conn.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS Student (id INTEGER PRIMARY KEY, name TEXT)''')
cursor.execute('''INSERT INTO Student VALUES (1, 'Anusha')''')
conn.commit()
df = pd.read_sql_query("SELECT * FROM Student", conn)
print(df)
cursor.execute("Update Student set name='Babitha' where id=1")
cursor.execute("Delete from Student where id=1")
conn.commit()
conn.close()