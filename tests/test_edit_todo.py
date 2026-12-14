from app import TODOS, app


def client():
    app.config["TESTING"] = True
    TODOS.clear()
    return app.test_client()


def login(c):
    return c.post("/login", data={"username": "demo", "password": "demo123"})


def test_edit_item_success_and_redirect():
    c = client()
    login(c)
    c.post("/", data={"item": "Original item"})
    response = c.post("/edit/0", data={"item": "  Updated item  "}, follow_redirects=True)
    assert response.status_code == 200
    assert b"Updated item" in response.data
    assert b"Original item" not in response.data
    assert TODOS["demo"] == ["Updated item"]


def test_edit_unauthenticated_redirects():
    c = client()
    response = c.post("/edit/0", data={"item": "Updated item"})
    assert response.status_code == 302
    assert "/login" in response.headers["Location"]


def test_edit_empty_item_returns_400_and_preserves_original():
    c = client()
    login(c)
    c.post("/", data={"item": "Keep me"})
    response = c.post("/edit/0", data={"item": "   "})
    assert response.status_code == 400
    assert TODOS["demo"] == ["Keep me"]


def test_edit_out_of_bounds_index_returns_404():
    c = client()
    login(c)
    c.post("/", data={"item": "Only item"})
    response_high = c.post("/edit/999", data={"item": "New text"})
    assert response_high.status_code == 404
    response_low = c.post("/edit/-1", data={"item": "New text"})
    assert response_low.status_code == 404
