from app import TODOS, app

def client():
    app.config['TESTING'] = True
    TODOS.clear()
    return app.test_client()

def login(c):
    return c.post('/login', data={'username': 'demo', 'password': 'demo123'})

def test_edit_item_success():
    c = client()
    login(c)
    c.post('/', data={'item': 'original'})
    response = c.post('/edit/0', data={'item': ' updated '}, follow_redirects=True)
    assert response.status_code == 200
    assert b'updated' in response.data
    assert TODOS['demo'][0] == 'updated'

def test_edit_item_empty_fails():
    c = client()
    login(c)
    c.post('/', data={'item': 'original'})
    response = c.post('/edit/0', data={'item': '   '})
    assert response.status_code == 400
    assert TODOS['demo'][0] == 'original'

def test_edit_item_nonexistent_index():
    c = client()
    login(c)
    response = c.post('/edit/999', data={'item': 'new'})
    assert response.status_code == 404

def test_edit_item_requires_login():
    c = client()
    response = c.post('/edit/0', data={'item': 'new'})
    assert response.status_code == 302
    assert '/login' in response.headers['Location']