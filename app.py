from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
import os

app = Flask(__name__)
app.secret_key = "secret123"

UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# ---------- DATABASE ----------
def get_db():
    return sqlite3.connect("database.db")

# ---------- HOME ----------
@app.route("/")
def home():
    return render_template("index.html")

# ---------- REGISTER ----------
@app.route("/register")
def register_page():
    return render_template("register.html")

@app.route("/register_user", methods=["POST"])
def register_user():
    name = request.form["name"]
    email = request.form["email"]
    password = request.form["password"]

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO users(name,email,password) VALUES(?,?,?)",
                   (name, email, password))
    conn.commit()
    conn.close()

    return redirect(url_for("login_page"))

# ---------- LOGIN ----------
@app.route("/login")
def login_page():
    return render_template("login.html")

@app.route("/login_user", methods=["POST"])
def login_user():
    email = request.form["email"]
    password = request.form["password"]

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE email=? AND password=?", (email, password))
    user = cursor.fetchone()
    conn.close()

    if user:
        session["user"] = email
        return redirect(url_for("dashboard"))
    else:
        return "Invalid Login"

# ---------- DASHBOARD ----------
@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login_page"))

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM items")
    items = cursor.fetchall()
    conn.close()

    return render_template("dashboard.html", items=items)

# ---------- ADD ITEM PAGE ----------
@app.route("/add_lost_item")
def add_lost_item():
    return render_template("add_item.html")

# ---------- ADD ITEM ----------
@app.route("/add_item", methods=["POST"])
def add_item():
    title = request.form["title"]
    description = request.form["description"]
    category = request.form["category"]
    location = request.form["location"]
    status = request.form["status"]
    date = request.form["date"]

    image = request.files["image"]
    image_filename = ""

    if image:
        image_filename = image.filename
        image.save(os.path.join(app.config["UPLOAD_FOLDER"], image_filename))

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO items(title,description,category,location,status,date,image,user_email)
    VALUES(?,?,?,?,?,?,?,?)
    """, (title, description, category, location, status, date, image_filename, session["user"]))

    conn.commit()
    conn.close()

    return redirect(url_for("dashboard"))

# ---------- CLAIM ITEM ----------
@app.route("/claim/<int:id>")
def claim_item(id):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("UPDATE items SET status='Claimed' WHERE id=?", (id,))
    
    conn.commit()
    conn.close()

    return redirect(url_for("dashboard"))

# ---------- LOGOUT ----------
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login_page"))

# ---------- RUN ----------
if __name__ == "__main__":
    app.run(debug=True)