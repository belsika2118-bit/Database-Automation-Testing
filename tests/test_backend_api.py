import pytest
import app as api_module

@pytest.fixture
def client(db,monkeypatch):
    monkeypatch.setattr(api_module,'get_connection',db)
    api_module.app.config['TESTING']=True
    return api_module.app.test_client()

def test_api_write_is_persisted_in_database(client,db):
    r=client.post('/api/students',json={'student_name':'Hari','email':'hari@test.com','age':21,'department_id':1})
    assert r.status_code==201
    sid=r.get_json()['student_id']
    with db() as c:
        row=c.execute('SELECT email FROM students WHERE student_id=?',(sid,)).fetchone()
    assert row['email']=='hari@test.com'

def test_api_read_joined_data(client):
    client.post('/api/students',json={'student_name':'Ira','email':'ira@test.com','age':20,'department_id':2})
    r=client.get('/api/students')
    assert r.status_code==200
    assert any(x['student_name']=='Ira' and x['department_name']=='Data Analytics' for x in r.get_json())

def test_api_rejects_invalid_foreign_key(client):
    r=client.post('/api/students',json={'student_name':'Jai','email':'jai@test.com','age':20,'department_id':999})
    assert r.status_code==400
