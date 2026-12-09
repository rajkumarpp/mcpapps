
import sqlite3

conn = sqlite3.connect("students.db")

conn.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    age INTEGER,
    marks REAL
)
""")

students = [
    (1, "Arun", 16, 85),
    (2, "Priya", 15, 92),
    (3, "Kavin", 16, 34),
    (4, "Meena", 15, 67),
    (5, "Rahul", 16, 28)
]

conn.executemany("""
INSERT OR IGNORE INTO students
(id, name, age, marks)
VALUES (?, ?, ?, ?)
""", students)

conn.commit()
conn.close()

print("Database created successfully!")
