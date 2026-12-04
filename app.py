import os
import sqlite3
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, jsonify

app = Flask(__name__)
DB_PATH = os.environ.get("DATABASE_PATH", "tasks.db")


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                unit_code TEXT NOT NULL,
                title TEXT NOT NULL,
                priority TEXT NOT NULL,
                due_date TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Pending',
                created_at TEXT NOT NULL
            )
        """)


init_db()


@app.route("/")
def index():
    status_filter = request.args.get("status", "All")
    with get_db() as conn:
        if status_filter != "All":
            tasks = conn.execute(
                "SELECT * FROM tasks WHERE status = ? ORDER BY due_date ASC",
                (status_filter,),
            ).fetchall()
        else:
            tasks = conn.execute(
                "SELECT * FROM tasks ORDER BY due_date ASC"
            ).fetchall()

        all_tasks = conn.execute("SELECT status FROM tasks").fetchall()

    total = len(all_tasks)
    completed = sum(1 for t in all_tasks if t["status"] == "Completed")
    pending = total - completed

    return render_template(
        "index.html",
        tasks=tasks,
        total=total,
        completed=completed,
        pending=pending,
        current_filter=status_filter,
    )


@app.route("/add", methods=["POST"])
def add_task():
    unit_code = request.form.get("unit_code", "").strip().upper()
    title = request.form.get("title", "").strip()
    priority = request.form.get("priority", "Medium")
    due_date = request.form.get("due_date", "")

    if unit_code and title and due_date:
        with get_db() as conn:
            conn.execute(
                """INSERT INTO tasks (unit_code, title, priority, due_date, status, created_at)
                   VALUES (?, ?, ?, ?, 'Pending', ?)""",
                (unit_code, title, priority, due_date, datetime.utcnow().isoformat()),
            )
    return redirect(url_for("index"))


@app.route("/toggle/<int:task_id>", methods=["POST"])
def toggle_task(task_id):
    with get_db() as conn:
        task = conn.execute("SELECT status FROM tasks WHERE id = ?", (task_id,)).fetchone()
        if task:
            new_status = "Completed" if task["status"] == "Pending" else "Pending"
            conn.execute("UPDATE tasks SET status = ? WHERE id = ?", (new_status, task_id))
    return redirect(url_for("index"))


@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    with get_db() as conn:
        conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    return redirect(url_for("index"))


@app.route("/api/tasks", methods=["GET"])
def api_tasks():
    with get_db() as conn:
        tasks = [dict(row) for row in conn.execute("SELECT * FROM tasks").fetchall()]
    return jsonify({"count": len(tasks), "tasks": tasks})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)