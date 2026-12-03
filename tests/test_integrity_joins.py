import sqlite3
import pytest

def test_primary_key_and_unique_email(db):
    with db() as c:
        c.execute('INSERT INTO students(student_name,email,age,department_id) VALUES(?,?,?,?)',('Dev','dev@test.com',20,1))
        with pytest.raises(sqlite3.IntegrityError):
            c.execute('INSERT INTO students(student_id,student_name,email,age,department_id) VALUES(1,?,?,?,?)',('Other','other@test.com',20,1))
        with pytest.raises(sqlite3.IntegrityError):
            c.execute('INSERT INTO students(student_name,email,age,department_id) VALUES(?,?,?,?)',('Else','dev@test.com',20,1))

def test_foreign_key_constraint(db):
    with db() as c:
        with pytest.raises(sqlite3.IntegrityError):
            c.execute('INSERT INTO students(student_name,email,age,department_id) VALUES(?,?,?,?)',('Esha','esha@test.com',20,999))

def test_check_constraint(db):
    with db() as c:
        with pytest.raises(sqlite3.IntegrityError):
            c.execute('INSERT INTO students(student_name,email,age,department_id) VALUES(?,?,?,?)',('Farah','farah@test.com',12,1))

def test_inner_join(db):
    with db() as c:
        c.execute('INSERT INTO students(student_name,email,age,department_id) VALUES(?,?,?,?)',('Gita','gita@test.com',22,2))
        rows=c.execute('SELECT s.student_name,d.department_name FROM students s INNER JOIN departments d ON s.department_id=d.department_id').fetchall()
    assert any(r['student_name']=='Gita' and r['department_name']=='Data Analytics' for r in rows)

def test_left_join(db):
    with db() as c:
        rows=c.execute('SELECT d.department_name,s.student_name FROM departments d LEFT JOIN students s ON d.department_id=s.department_id').fetchall()
    assert any(r['department_name']=='Software Testing' and r['student_name'] is None for r in rows)
