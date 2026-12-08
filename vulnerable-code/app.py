"""
VULNERABLE demo app (CYSE303 - SAST project).
!!! DO NOT USE IN PRODUCTION - every weakness here is on purpose !!!

Weaknesses planted on purpose:
  1. SQL Injection        -> /login   (query built with string concatenation)
  2. Command Injection    -> /ping    (user input goes into a shell command)
  3. Hardcoded secrets    -> SECRET_KEY / API_KEY written inside the code
  4. Weak hashing (MD5)   -> passwords are stored as plain MD5
  5. Debug mode enabled   -> app.run(debug=True)
"""
import hashlib
import os
import sqlite3
import subprocess

from flask import Flask, jsonify, request

app = Flask(__name__)

# [Weakness 3] Hardcoded secrets
app.secret_key = "super-secret-key-123"
API_KEY = "sk_live_51H8xExampleHardcodedKey"

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "users.db")


def md5_hash(text):
    # [Weakness 4] MD5 is fast and broken for passwords
    return hashlib.md5(text.encode()).hexdigest()


def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("DROP TABLE IF EXISTS users")
    conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)")
    conn.execute("INSERT INTO users (username, password) VALUES ('admin', '%s')" % md5_hash("Adm1n#Secret"))
    conn.execute("INSERT INTO users (username, password) VALUES ('student', '%s')" % md5_hash("student123"))
    conn.commit()
    conn.close()


@app.route("/")
def home():
    return "Vulnerable demo app. Try POST /login or GET /ping?host=127.0.0.1"


@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "")
    password = request.form.get("password", "")

    # [Weakness 1] SQL Injection: user input is concatenated into the query
    query = (
        "SELECT * FROM users WHERE username = '" + username
        + "' AND password = '" + md5_hash(password) + "'"
    )
    conn = sqlite3.connect(DB_PATH)
    row = conn.execute(query).fetchone()
    conn.close()

    if row:
        return jsonify(status="success", message="Welcome " + row[1] + "!")
    return jsonify(status="failed", message="Wrong username or password"), 401


@app.route("/ping")
def ping():
    host = request.args.get("host", "127.0.0.1")
    flag = "-n" if os.name == "nt" else "-c"

    # [Weakness 2] Command Injection: shell=True + user input
    result = subprocess.run(
        "ping " + flag + " 1 " + host,
        shell=True, capture_output=True, text=True, timeout=15,
    )
    return jsonify(output=result.stdout + result.stderr)


if __name__ == "__main__":
    init_db()
    # [Weakness 5] debug=True exposes the Werkzeug debugger
    app.run(host="127.0.0.1", port=5000, debug=True)
