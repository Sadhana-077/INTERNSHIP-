import sqlite3

conn = sqlite3.connect("student.db")

cursor = conn.cursor()

cursor.execute(
    "CREATE TABLE IF NOT EXISTS students(id INTEGER PRIMARY KEY, name TEXT)"
)

print("Table Created")

conn.close()