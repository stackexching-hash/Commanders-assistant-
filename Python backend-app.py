
from flask import Flask, request, jsonify, render_template
from datetime import datetime
import sqlite3

app = Flask(__name__)

DATABASE = "commander.db"

def init_db():
    conn = sqlite3.connect(DATABASE)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS command_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            command TEXT NOT NULL,
            response TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def execute_command(command):
    cmd = command.strip().lower()

    if cmd == "help":
        return "Commands: help, status, time, hello"

    elif cmd == "status":
        return "Commander AI Backend: Online\nCommand Engine: Active"

    elif cmd == "time":
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    elif cmd == "hello":
        return "Hello! Commander AI is ready."

    else:
        return f"Unknown command: {command}. Type help."

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({
        "status": "online",
        "server": "Commander AI",
        "backend": "Python Flask"
    })

@app.route("/api/command", methods=["POST"])
def command():
    data = request.get_json(silent=True) or {}
    user_command = data.get("command", "")

    if not isinstance(user_command, str) or not user_command.strip():
        return jsonify({
            "success": False,
            "error": "Command is required"
        }), 400

    if len(user_command) > 200:
        return jsonify({
            "success": False,
            "error": "Command is too long"
        }), 400

    response = execute_command(user_command)

    conn = sqlite3.connect(DATABASE)
    conn.execute(
        """INSERT INTO command_history
        (command, response, created_at)
        VALUES (?, ?, ?)""",
        (
            user_command,
            response,
            datetime.now().isoformat()
        )
    )
    conn.commit()
    conn.close()

    return jsonify({
        "success": True,
        "command": user_command,
        "response": response
    })

@app.route("/api/history", methods=["GET"])
def history():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row

    rows = conn.execute("""
        SELECT id, command, response, created_at
        FROM command_history
        ORDER BY id DESC LIMIT 50
    """).fetchall()

    conn.close()

    return jsonify({
        "success": True,
        "history": [dict(row) for row in rows]
    })

if __name__ == "__main__":
    init_db()
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
