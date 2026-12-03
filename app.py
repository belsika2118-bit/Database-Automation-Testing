from flask import Flask, jsonify, request
from database import get_connection, initialize_database
app = Flask(__name__)

@app.route('/')
def home():
    return {"message": "Student Management API is running! 404 pochu!"}

initialize_database()

@app.get('/health')
def health():
    return jsonify(status='UP'), 200

@app.get('/api/students')
def students():
    with get_connection() as con:
        rows = con.execute('''SELECT s.student_id,s.student_name,s.email,s.age,
          d.department_name FROM students s JOIN departments d
          ON s.department_id=d.department_id ORDER BY s.student_id''').fetchall()
    return jsonify([dict(r) for r in rows]), 200

@app.get('/api/students/<int:sid>')
def student(sid):
    with get_connection() as con:
        row = con.execute('''SELECT s.*,d.department_name FROM students s
          JOIN departments d ON s.department_id=d.department_id
          WHERE s.student_id=?''',(sid,)).fetchone()
    return (jsonify(dict(row)),200) if row else (jsonify(error='Not found'),404)

@app.post('/api/students')
def create_student():
    data=request.get_json(silent=True) or {}
    required=('student_name','email','age','department_id')
    if any(k not in data for k in required):
        return jsonify(error='All fields are required'),400
    try:
        with get_connection() as con:
            cur=con.execute('INSERT INTO students(student_name,email,age,department_id) VALUES(?,?,?,?)',
              tuple(data[k] for k in required))
            sid=cur.lastrowid
    except Exception as exc:
        return jsonify(error=str(exc)),400
    return jsonify(message='Created',student_id=sid),201

@app.put('/api/students/<int:sid>')
def update_student(sid):
    data=request.get_json(silent=True) or {}
    try:
        with get_connection() as con:
            cur=con.execute('UPDATE students SET student_name=?,email=?,age=?,department_id=? WHERE student_id=?',
              (data.get('student_name'),data.get('email'),data.get('age'),data.get('department_id'),sid))
            if cur.rowcount==0: return jsonify(error='Not found'),404
    except Exception as exc:
        return jsonify(error=str(exc)),400
    return jsonify(message='Updated'),200

@app.delete('/api/students/<int:sid>')
def delete_student(sid):
    with get_connection() as con:
        cur=con.execute('DELETE FROM students WHERE student_id=?',(sid,))
    return ('',204) if cur.rowcount else (jsonify(error='Not found'),404)

if __name__=='__main__':
    app.run(host='127.0.0.1',port=5001)
