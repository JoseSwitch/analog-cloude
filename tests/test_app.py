import pytest
from app import create_app


@pytest.fixture
def client():
    # Use in-memory SQLite for tests
    app = create_app({'TESTING': True, 'SQLALCHEMY_DATABASE_URI': 'sqlite:///:memory:'})
    return app.test_client()


def test_index(client):
    r = client.get('/')
    assert r.status_code == 200
    assert b'Task Manager' in r.data


def test_tasks_crud(client):
    # initially empty
    r = client.get('/api/tasks')
    assert r.status_code == 200
    assert r.get_json() == []

    # register and login
    r = client.post('/register', json={'username': 'tester', 'password': 'pw'})
    assert r.status_code == 201
    r = client.post('/login', json={'username': 'tester', 'password': 'pw'})
    assert r.status_code == 200

    # create
    r = client.post('/api/tasks', json={'title': 'Test Task'})
    assert r.status_code == 201
    created = r.get_json()
    assert created['title'] == 'Test Task'
    task_id = created['id']

    # get single
    r = client.get(f'/api/tasks/{task_id}')
    assert r.status_code == 200
    assert r.get_json()['id'] == task_id

    # update
    r = client.put(f'/api/tasks/{task_id}', json={'completed': True})
    assert r.status_code == 200
    assert r.get_json()['completed'] is True

    # delete
    r = client.delete(f'/api/tasks/{task_id}')
    assert r.status_code == 204

    # now empty again
    r = client.get('/api/tasks')
    assert r.status_code == 200
    assert r.get_json() == []
