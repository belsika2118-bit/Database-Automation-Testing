import sqlite3
from pathlib import Path
DB_PATH = Path(__file__).with_name("students.db")

def get_connection():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys=ON")
    return con

def initialize_database():
    with get_connection() as con:
        con.executescript('''
        CREATE TABLE IF NOT EXISTS departments(
          department_id INTEGER PRIMARY KEY,
          department_name TEXT NOT NULL UNIQUE
        );
        CREATE TABLE IF NOT EXISTS students(
          student_id INTEGER PRIMARY KEY AUTOINCREMENT,
          student_name TEXT NOT NULL,
          email TEXT NOT NULL UNIQUE,
          age INTEGER NOT NULL CHECK(age >= 16),
          department_id INTEGER NOT NULL,
          FOREIGN KEY(department_id) REFERENCES departments(department_id)
        );
        INSERT OR IGNORE INTO departments VALUES
          (1,'Computer Science'),(2,'Data Analytics'),(3,'Software Testing');
        ''')
