import pytest
from app import create_app


@pytest.fixture
def client():
    app = create_app({'TESTING': True, 'SQLALCHEMY_DATABASE_URI': 'sqlite:///:memory:'})
    return app.test_client()


def test_index_contains_ui(client):
    r = client.get('/')
    assert r.status_code == 200
    html = r.get_data(as_text=True)
    # Check for key UI elements
    assert 'id="tasks"' in html
    assert 'id="createForm"' in html
    assert 'id="authLinks"' in html or 'id="userInfo"' in html
    assert 'Task Manager' in html
