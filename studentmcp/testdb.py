
import sqlite3

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM students")

for student in cursor.fetchall():
    print(student)

conn.close()