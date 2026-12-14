from app import TODOS, app

def client():
    app.config["TESTING"] = True
    TODOS.clear()
    return app.test_client()

def login(c, username="demo"):
    return c.post("/login", data={"username": username, "password": "demo123"})

def test_us1_c1_and_c2_clear_removes_items_and_redirects():
    c = client()
    login(c)
    c.post("/", data={"item": "Alpha"})
    c.post("/", data={"item": "Beta"})
    res = c.post("/clear", follow_redirects=True)
    assert res.status_code == 200
    assert b"Alpha" not in res.data
    assert b"Beta" not in res.data
    assert TODOS.get("demo") == []

def test_us1_c3_other_users_unaffected():
    c = client()
    TODOS["user_a"] = ["Item A"]
    TODOS["user_b"] = ["Item B"]
    login(c, username="user_a")
    c.post("/clear")
    assert TODOS.get("user_a") == []
    assert TODOS.get("user_b") == ["Item B"]

def test_us2_c1_and_c2_unauthenticated_clear_redirects_and_deletes_nothing():
    c = client()
    TODOS["demo"] = ["Protected"]
    res = c.post("/clear")
    assert res.status_code == 302
    assert "/login" in res.headers["Location"]
    assert TODOS.get("demo") == ["Protected"]
