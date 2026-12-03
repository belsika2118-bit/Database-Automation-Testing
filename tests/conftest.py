import pytest
import database

@pytest.fixture
def db(tmp_path, monkeypatch):
    monkeypatch.setattr(database,'DB_PATH',tmp_path/'test.db')
    database.initialize_database()
    yield database.get_connection
