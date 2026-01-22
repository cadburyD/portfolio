from flask import Flask, render_template, request, redirect, session, url_for, flash
import sqlite3
import smtplib
from email.message import EmailMessage
import os  # <-- Added for Render PORT

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "your_fallback_secret_key")  # Use env variable on Render

# Admin credentials
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "Deepika@2026!")  # Optional: use env var for security

# ---------------- HOME & CONTACT ----------------
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/contact", methods=["POST"])
def contact():
    name = request.form.get("name")
    email = request.form.get("email")
    message = request.form.get("message")
    # Store messages in database (contacts table)
    conn = sqlite3.connect("database.db")
    cur = conn.cursor()
    cur.execute("INSERT INTO contacts (name, email, message) VALUES (?, ?, ?)", (name, email, message))
    conn.commit()
    conn.close()

    send_confirmation_email(email, name)
    flash("Message sent successfully!", "success")
    return redirect(url_for("home"))

# ---------------- EMAIL ----------------
def send_confirmation_email(user_email, name):
    msg = EmailMessage()
    msg.set_content(
        f"Hi {name},\n\nYour message was received successfully.\nI’ll contact you soon.\n\n— Deepika"
    )
    msg["Subject"] = "Message Received ✔"
    msg["From"] = "yourgmail@gmail.com"
    msg["To"] = user_email

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login("sahadeepika2005@gmail.com", os.environ.get("EMAIL_PASSWORD"))
        server.send_message(msg)

# ---------------- ADMIN LOGIN & DASHBOARD ----------------
@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        if (request.form.get("username") == ADMIN_USERNAME and 
            request.form.get("password") == ADMIN_PASSWORD):
            session["admin"] = True
            return redirect(url_for("admin_dashboard"))
        else:
            error = "Incorrect username or password"
    return render_template("login.html", error=error)

@app.route("/logout")
def logout():
    session.pop("admin", None)
    return redirect(url_for("home"))

@app.route("/admin")
def admin_dashboard():
    if not session.get("admin"):
        return redirect(url_for("login"))
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    cur.execute("SELECT name, email, message FROM contacts ORDER BY id DESC")
    messages = cur.fetchall()
    conn.close()
    return render_template("admin.html", messages=messages)

# ---------------- RUN APP ----------------
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))  # Use Render's PORT variable
    app.run(host="0.0.0.0", port=port, debug=True)
