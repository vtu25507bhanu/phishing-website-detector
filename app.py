from flask import Flask, render_template, request, redirect, url_for, session
from werkzeug.security import generate_password_hash, check_password_hash
from predict import predict_url
from database import (
    init_db, create_user, get_user_by_username, get_user_by_email,
    get_user_by_id, save_scan, get_scans_by_user, get_stats_by_user
)
import functools

app = Flask(__name__)
app.secret_key = "change-this-to-a-random-secret-key-later"
init_db()

def login_required(view):
    @functools.wraps(view)
    def wrapped(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for("login"))
        return view(*args, **kwargs)
    return wrapped

@app.context_processor
def inject_user():
    user = None
    if "user_id" in session:
        user = get_user_by_id(session["user_id"])
    return {"current_user": user}

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not username or not email or not password:
            return render_template("register.html", error="All fields are required.")
        if get_user_by_username(username):
            return render_template("register.html", error="Username already taken.")
        if get_user_by_email(email):
            return render_template("register.html", error="Email already registered.")

        password_hash = generate_password_hash(password)
        create_user(username, email, password_hash)
        return redirect(url_for("login"))

    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        user = get_user_by_username(username)
        if user is None or not check_password_hash(user["password_hash"], password):
            return render_template("login.html", error="Invalid username or password.")

        session["user_id"] = user["id"]
        session["username"] = user["username"]
        return redirect(url_for("index"))

    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))

@app.route("/predict", methods=["POST"])
@login_required
def predict():
    url = request.form.get("url", "").strip()
    if not url:
        return render_template("index.html", error="Please enter a URL.")
    if not url.startswith(("http://", "https://")):
        url = "http://" + url

    result = predict_url(url)
    save_scan(session["user_id"], result["url"], result["label"], result["confidence"])
    return render_template("result.html", result=result)

@app.route("/history")
@login_required
def history():
    scans = get_scans_by_user(session["user_id"])
    stats = get_stats_by_user(session["user_id"])
    return render_template("history.html", scans=scans, stats=stats)

@app.route("/about")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    app.run(debug=True, port=8000)
