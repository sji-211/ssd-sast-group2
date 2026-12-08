"""
FIXED version of the demo app (CYSE303 - SAST project).
Every weakness from vulnerable-code/app.py is fixed here, with a comment
explaining WHAT was changed and WHY.
"""
import ipaddress
import os
import re
import sqlite3
import subprocess

from flask import Flask, jsonify, request
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)

# [Fix 3] Secrets come from environment variables, not from the source code.
# (A random fallback is used only so the demo starts; a real app should refuse
#  to start without a proper secret loaded from a vault or an untracked .env.)
app.secret_key = os.environ.get("APP_SECRET_KEY") or os.urandom(32)
API_KEY = os.environ.get("APP_API_KEY")

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "users.db")

# Only letters, digits, dots and dashes are allowed in a hostname.
HOSTNAME_RE = re.compile(r"^[A-Za-z0-9]([A-Za-z0-9\-.]{0,251}[A-Za-z0-9])?$")


def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("DROP TABLE IF EXISTS users")
    conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)")
    # [Fix 4] Salted, slow hash (werkzeug) instead of plain MD5.
    # [Fix 1] The ? placeholders keep data separate from the SQL command.
    conn.execute("INSERT INTO users (username, password) VALUES (?, ?)",
                 ("admin", generate_password_hash("Adm1n#Secret")))
    conn.execute("INSERT INTO users (username, password) VALUES (?, ?)",
                 ("student", generate_password_hash("student123")))
    conn.commit()
    conn.close()


def is_valid_host(host):
    """Accept only a real IP address or a clean hostname."""
    try:
        ipaddress.ip_address(host)
        return True
    except ValueError:
        return bool(HOSTNAME_RE.match(host))


@app.route("/")
def home():
    return "Fixed demo app. Try POST /login or GET /ping?host=127.0.0.1"


@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "")
    password = request.form.get("password", "")

    # [Fix 1] Parameterized query: the input is DATA, it can never become SQL.
    conn = sqlite3.connect(DB_PATH)
    row = conn.execute(
        "SELECT id, username, password FROM users WHERE username = ?", (username,)
    ).fetchone()
    conn.close()

    # The password is checked in Python against the salted hash.
    if row and check_password_hash(row[2], password):
        return jsonify(status="success", message="Welcome " + row[1] + "!")
    return jsonify(status="failed", message="Wrong username or password"), 401


@app.route("/ping")
def ping():
    host = request.args.get("host", "127.0.0.1")

    # [Fix 2a] Validate input with an allow-list before using it.
    if not is_valid_host(host):
        return jsonify(error="Invalid host"), 400

    flag = "-n" if os.name == "nt" else "-c"

    # [Fix 2b] No shell: arguments are passed as a list, so ';' '&' '|'
    # have no special meaning.
    try:
        result = subprocess.run(
            ["ping", flag, "1", host],
            capture_output=True, text=True, timeout=15,
        )
    except (OSError, subprocess.TimeoutExpired):
        # Do not crash or leak internal details if ping is missing or too slow.
        return jsonify(error="Ping could not be completed"), 503
    return jsonify(output=result.stdout + result.stderr)


if __name__ == "__main__":
    init_db()
    # [Fix 5] debug is OFF. Different port so both versions can run together.
    app.run(host="127.0.0.1", port=5001, debug=False)
