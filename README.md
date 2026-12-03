# Student Management System – Database Automation Testing

## Stack
Python, SQLite, Flask, SQL, PyTest and pytest-html.

## Install (Windows PowerShell)
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run tests
```powershell
mkdir reports
python -m pytest
```
Tests use a temporary isolated database. HTML report: reports/database-report.html.

## Start the sample backend
```powershell
python app.py
```
API base URL: http://127.0.0.1:5001

## API routes
- GET /health
- GET /api/students
- GET /api/students/1
- POST /api/students with JSON fields student_name, email, age, department_id
- PUT /api/students/1 with all student fields
- DELETE /api/students/1

## Database
departments.department_id is the primary key. students.student_id is the primary key.
students.department_id is a foreign key. Student email is UNIQUE and age has a CHECK constraint.
SQLite foreign-key enforcement is enabled for each connection.

## Topics
SELECT, INSERT, UPDATE, DELETE, INNER JOIN, LEFT JOIN, Python sqlite3 connectivity,
backend API-to-database verification and data integrity constraints.

The sample API creates students.db in the project folder. Tests run against temporary
databases so they do not change the application database. Run tests locally to verify.
