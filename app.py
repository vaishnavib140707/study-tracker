from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "studytrackersecret"


# CREATE DATABASE
def init_db():

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tasks(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        task TEXT,
        due_date TEXT,
        completed INTEGER
    )
    """)

    conn.commit()
    conn.close()


init_db()


@app.route("/")
def home():
    return redirect("/login")


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password)
        )

        user = cursor.fetchone()

        conn.close()

        if user:
            session["username"] = username
            return redirect("/dashboard")

        else:
            return "Invalid Username or Password"

    return render_template("login.html")


@app.route("/register", methods=["POST"])
def register():

    username = request.form["username"]
    password = request.form["password"]

    try:
        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO users(username,password) VALUES(?,?)",
            (username, password)
        )

        conn.commit()
        conn.close()

        return redirect("/login")

    except:
        return "Username already exists"


@app.route("/logout")
def logout():

    session.pop("username", None)
    return redirect("/login")
@app.route("/dashboard", methods=["GET", "POST"])
def dashboard():

    if "username" not in session:
        return redirect("/login")

    username = session["username"]

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    if request.method == "POST":

        task = request.form["task"]
        due_date = request.form["due_date"]

        cursor.execute(
            "INSERT INTO tasks(username,task,due_date,completed) VALUES(?,?,?,?)",
            (username, task, due_date, 0)
        )

        conn.commit()

    cursor.execute(
        "SELECT * FROM tasks WHERE username=?",
        (username,)
    )

    tasks = cursor.fetchall()

    conn.close()

    return render_template(
        "dashboard.html",
        tasks=tasks,
        username=username
    )
@app.route("/complete/<int:task_id>")
def complete(task_id):

    if "username" not in session:
        return redirect("/login")

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE tasks SET completed=1 WHERE id=?",
        (task_id,)
    )

    conn.commit()
    conn.close()

    return redirect("/dashboard")
@app.route("/delete/<int:task_id>")
def delete(task_id):

    if "username" not in session:
        return redirect("/login")

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM tasks WHERE id=?",
        (task_id,)
    )

    conn.commit()
    conn.close()

    return redirect("/dashboard")
@app.route("/edit/<int:task_id>", methods=["GET", "POST"])
def edit(task_id):

    if "username" not in session:
        return redirect("/login")

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    if request.method == "POST":

        task = request.form["task"]
        due_date = request.form["due_date"]

        cursor.execute(
            "UPDATE tasks SET task=?, due_date=? WHERE id=?",
            (task, due_date, task_id)
        )

        conn.commit()
        conn.close()

        return redirect("/dashboard")

    cursor.execute(
        "SELECT * FROM tasks WHERE id=?",
        (task_id,)
    )

    task = cursor.fetchone()

    conn.close()

    return render_template(
        "edit.html",
        task=task
    )

if __name__ == "__main__":
    app.run(debug=True)