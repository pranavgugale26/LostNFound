from flask import Flask, render_template, request, redirect, session, url_for, flash, send_from_directory
import sqlite3, os
from datetime import datetime, timedelta

app = Flask(__name__)
app.secret_key = "lostnfound_secret"
app.config["UPLOAD_FOLDER"] = "uploads"

def get_db():
    return sqlite3.connect("database.db")

def format_datetime(value):
    if not value:
        return ""
    dt = datetime.strptime(value, "%Y-%m-%dT%H:%M")

    day = dt.day
    suffix = "th" if 11 <= day <= 13 else {1:"st",2:"nd",3:"rd"}.get(day % 10, "th")

    return dt.strftime(f"%A, {day}{suffix} %b %Y · %I:%M %p")
app.jinja_env.filters["pretty_date"] = format_datetime

# ---------- INIT DB ---------
db = get_db()
c = db.cursor()

c.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    email TEXT UNIQUE,
    password TEXT
)
""")

c.execute("""
CREATE TABLE IF NOT EXISTS items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    type TEXT,
    category TEXT,
    title TEXT,
    description TEXT,
    location TEXT,
    date_time TEXT,
    contact TEXT,
    image TEXT,
    user TEXT
)
""")
db.commit()
db.close()

# ---------- IMAGE SERVE ----------
@app.route("/uploads/<path:filename>")
def uploaded_file(filename):
    return send_from_directory(app.config["UPLOAD_FOLDER"], filename)

# ---------- AUTH ----------
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        db = get_db()
        user = db.execute(
            "SELECT username FROM users WHERE email=? AND password=?",
            (email, password)
        ).fetchone()

        if user:
            session["user"] = user[0]
            return redirect("/dashboard")
        else:
            flash("Invalid email or password")

    return render_template("login.html")

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        try:
            db = get_db()
            db.execute(
                "INSERT INTO users (username,email,password) VALUES (?,?,?)",
                (request.form["username"], request.form["email"], request.form["password"])
            )
            db.commit()
            flash("Account created successfully!")
            return redirect("/")
        except:
            flash("Email already exists")

    return render_template("signup.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

# ---------- DASHBOARD ----------
@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect("/")

    db = get_db()
    items = db.execute("SELECT * FROM items").fetchall()

    six_hours_ago = datetime.now() - timedelta(hours=6)
    recent = db.execute(
        "SELECT COUNT(*) FROM items WHERE datetime(date_time) >= ?",
        (six_hours_ago.strftime("%Y-%m-%d %H:%M"),)
    ).fetchone()[0]

    return render_template(
        "dashboard.html",
        items=items,
        user=session["user"],
        recent=recent
    )

# ---------- ADD ITEM ----------
@app.route("/add", methods=["GET", "POST"])
def add_item():
    if "user" not in session:
        return redirect("/")

    if request.method == "POST":
        image = request.files["image"]
        filename = None

        if image:
            filename = f"{datetime.now().timestamp()}_{image.filename}"
            image.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))

        db = get_db()
        db.execute("""
        INSERT INTO items
        (type,category,title,description,location,date_time,contact,image,user)
        VALUES (?,?,?,?,?,?,?,?,?)
        """, (
            request.form["type"],
            request.form["category"],
            request.form["title"],
            request.form["description"],
            request.form["location"],
            request.form["date_time"],
            request.form["contact"],
            filename,
            session["user"]
        ))
        db.commit()
        return redirect("/dashboard")

    return render_template("add_item.html")

@app.route("/delete/<int:id>")
def delete(id):
    db = get_db()
    db.execute("DELETE FROM items WHERE id=?", (id,))
    db.commit()
    return redirect("/dashboard")

if __name__ == "__main__":
    app.run(debug=True)

