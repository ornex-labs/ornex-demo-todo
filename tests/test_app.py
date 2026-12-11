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
    # Register another user to test that other users' items remain unaffected
    from app import USERS
    USERS["other"] = "demo123"
    TODOS["other"] = ["Other item"]

    login(c)
    c.post("/", data={"item": "My item"})
    assert b"My item" in c.get("/").data

    res = c.post("/clear", follow_redirects=True)
    assert res.status_code == 200
    assert b"My item" not in res.data
    assert TODOS["other"] == ["Other item"]


def test_clear_requires_login():
    c = client()
    TODOS["demo"] = ["Should not be cleared"]
    res = c.post("/clear")
    assert res.status_code == 302
    assert "/login" in res.headers["Location"]
    assert TODOS["demo"] == ["Should not be cleared"]
