def test_select(db):
    with db() as c:
        rows=c.execute('SELECT * FROM departments').fetchall()
    assert len(rows)==3

def test_insert_and_select(db):
    with db() as c:
        cur=c.execute('INSERT INTO students(student_name,email,age,department_id) VALUES(?,?,?,?)',
          ('Asha','asha@test.com',21,1))
        row=c.execute('SELECT * FROM students WHERE student_id=?',(cur.lastrowid,)).fetchone()
    assert row['student_name']=='Asha'

def test_update(db):
    with db() as c:
        cur=c.execute('INSERT INTO students(student_name,email,age,department_id) VALUES(?,?,?,?)',
          ('Bala','bala@test.com',22,2))
        c.execute('UPDATE students SET age=? WHERE student_id=?',(23,cur.lastrowid))
        row=c.execute('SELECT age FROM students WHERE student_id=?',(cur.lastrowid,)).fetchone()
    assert row['age']==23

def test_delete(db):
    with db() as c:
        cur=c.execute('INSERT INTO students(student_name,email,age,department_id) VALUES(?,?,?,?)',
          ('Chetan','chetan@test.com',20,3))
        sid=cur.lastrowid
        c.execute('DELETE FROM students WHERE student_id=?',(sid,))
        assert c.execute('SELECT * FROM students WHERE student_id=?',(sid,)).fetchone() is None
