from app import TODOS, app


def client():
    app.config["TESTING"] = True
    TODOS.clear()
    return app.test_client()


def login(c):
    return c.post("/login", data={"username": "demo", "password": "demo123"})


def test_no_todos_message():
    c = client()
    login(c)
    response = c.get("/")
    assert b"No todos yet" in response.data


def test_one_todo_message():
    c = client()
    login(c)
    c.post("/", data={"item": "Buy apples"})
    response = c.get("/")
    assert b"1 todo" in response.data
    assert b"No todos yet" not in response.data


def test_multiple_todos_message():
    c = client()
    login(c)
    c.post("/", data={"item": "Buy apples"})
    c.post("/", data={"item": "Pay bills"})
    c.post("/", data={"item": "Clean room"})
    response = c.get("/")
    assert b"3 todos" in response.data
    assert b"1 todo" not in response.data
