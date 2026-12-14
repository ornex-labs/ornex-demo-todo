"""A small todo app used as the demo repository for Ornex."""

from flask import Flask, abort, redirect, render_template, request, session, url_for

app = Flask(__name__)
app.secret_key = "demo-only-not-secret"

USERS = {"demo": "demo123"}
TODOS: dict[str, list[str]] = {}


@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form.get("username", "")
        if USERS.get(username) == request.form.get("password"):
            session["user"] = username
            return redirect(url_for("index"))
        error = "Wrong username or password"
    return render_template("login.html", error=error)


@app.route("/", methods=["GET", "POST"])
def index():
    user = session.get("user")
    if not user:
        return redirect(url_for("login"))
    if request.method == "POST":
        item = request.form.get("item", "").strip()
        if item:
            TODOS.setdefault(user, []).append(item)
    return render_template("index.html", todos=TODOS.get(user, []))


@app.route("/edit/<int:index>", methods=["POST"])
def edit(index):
    user = session.get("user")
    if not user:
        return redirect(url_for("login"))
    user_todos = TODOS.get(user, [])
    if index < 0 or index >= len(user_todos):
        abort(404)
    new_item = request.form.get("item", "").strip()
    if not new_item:
        return "", 400
    user_todos[index] = new_item
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
