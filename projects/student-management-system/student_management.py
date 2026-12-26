"""Student Management System using Python + SQLite.
Features: add, update, delete, view students.
Run: python student_management.py
"""
import sqlite3

conn = sqlite3.connect("students.db")
conn.execute("""CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    course TEXT NOT NULL,
    marks REAL
)""")

def add_student(name, course, marks):
    conn.execute("INSERT INTO students (name, course, marks) VALUES (?, ?, ?)", (name, course, marks))
    conn.commit()

def update_student(student_id, name, course, marks):
    conn.execute("UPDATE students SET name=?, course=?, marks=? WHERE id=?", (name, course, marks, student_id))
    conn.commit()

def delete_student(student_id):
    conn.execute("DELETE FROM students WHERE id=?", (student_id,))
    conn.commit()

def view_students():
    return conn.execute("SELECT * FROM students ORDER BY id").fetchall()

if __name__ == "__main__":
    add_student("Sample Student", "MCA", 85)
    for row in view_students():
        print(row)
