from app import TODOS, app

def client():
    app.config["TESTING"] = True
    TODOS.clear()
    return app.test_client()

def test_delete_features_comprehensive():
    c = client()
    # Login demo user
    c.post("/login", data={"username": "demo", "password": "demo123"})
    
    # Add items
    c.post("/", data={"item": "Apple"})
    c.post(",", data={"item": "Banana"}) # Wait, flask post form
    c.post("/", data={"item": "Banana"})
    
    resp = c.get("/")
    # US-1#1, US-1#2: Verify delete button rendered next to every todo and uniquely associated
    assert b"action=\"/delete/0\"" in resp.data
    assert b"action=\"/delete/1\"" in resp.data
    
    # US-2#1, US-2#2, US-3#2: Delete first item, ensure only that item is removed and other remains
    c.post("/delete/0")
    resp2 = c.get("/")
    assert b"Apple" not in resp2.data
    assert b"Banana" in resp2.data
    
    # US-2#3: Verify items belonging to other users are not affected
    TODOS["otheruser"] = ["SecretItem"]
    c.post("/delete/0") # Delete demo user's remaining item
    assert "SecretItem" in TODOS["otheruser"]
