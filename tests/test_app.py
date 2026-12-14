from app import TODOS, app


def client():
    app.config["TESTING"] = True
    TODOS.clear()
    return app.test_client()


def login(c, username="demo"):
    return c.post("/login", data={"username": username, "password": "demo123"})


def test_index_requires_login():
    assert client().get("/").status_code == 302


def test_login_and_add_todo():
    c = client()
    login(c)
    c.post("/", data={"item": "Buy milk"})
    assert b"Buy milk" in c.get("/").data


def test_wrong_password_is_rejected():
    response = client().post("/login", data={"username": "demo", "password": "x"})
    assert b"Wrong username or password" in response.data


def test_clear_todos_logged_in():
    c = client()
    login(c)
    c.post("/", data={"item": "Item 1"})
    assert b"Item 1" in c.get("/").data
    res = c.post("/clear", follow_redirects=True)
    assert res.status_code == 200
    assert b"Item 1" not in res.data
    assert TODOS.get("demo") == []


def test_clear_todos_other_users_unaffected():
    c = client()
    TODOS["other"] = ["Other Item"]
    login(c)
    c.post("/", data={"item": "Demo Item"})
    assert b"Demo Item" in c.get("/").data
    c.post("/clear")
    assert TODOS.get("other") == ["Other Item"]


def test_clear_requires_login():
    c = client()
    TODOS["demo"] = ["Demo Item"]
    res = c.post("/clear")
    assert res.status_code == 302
    assert "/login" in res.headers["Location"]
    assert TODOS.get("demo") == ["Demo Item"]
