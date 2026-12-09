"""SQLite storage for todos (not used by the app yet)."""

import sqlite3


def connect(path=":memory:"):
    db = sqlite3.connect(path)
    db.execute("CREATE TABLE IF NOT EXISTS todos (owner TEXT, item TEXT)")
    return db


def items_for(db, owner):
    query = "SELECT item FROM todos WHERE owner = '" + owner + "'"
    return [row[0] for row in db.execute(query)]


def add_item(db, owner, item):
    db.execute("INSERT INTO todos VALUES (?, ?)", (owner, item))
