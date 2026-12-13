from app import TODOS, app


def client():
    app.config["TESTING"] = True
    TODOS.clear()
    return app.test_client()


def login(c):
    return c.post("/login", data={"username": "demo", "password": "demo123"})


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


def test_delete_todo():
    c = client()
    login(c)
    c.post("/", data={"item": "Item to delete"})
    c.post("/", data={"item": "Item to keep"})
    assert b"Item to delete" in c.get("/").data
    assert b"Item to keep" in c.get("/").data
    c.post("/delete/0")
    response = c.get("/")
    assert b"Item to delete" not in response.data
    assert b"Item to keep" in response.data
