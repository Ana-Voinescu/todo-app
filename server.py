import uuid
import os
from datetime import datetime
import mysql.connector
from dotenv import load_dotenv
from flask import Flask, jsonify, request, render_template

load_dotenv()

app = Flask(__name__)

DB_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
    "database": os.getenv("DB_NAME")
}


def get_db():
    return mysql.connector.connect(**DB_CONFIG)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/tasks", methods=["GET"])
def get_tasks():
    conn = get_db()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT id, text, created_at FROM tasks")
    tasks = cursor.fetchall()
    cursor.close()
    conn.close()
    for task in tasks:
        task["created_at"] = task["created_at"].isoformat()
    return jsonify(tasks)


@app.route("/api/tasks", methods=["POST"])
def add_task():
    data = request.get_json()
    text = data.get("text", "").strip()
    if not text:
        return jsonify({"error": "Text is required"}), 400
    task = {
        "id": str(uuid.uuid4())[:8],
        "text": text,
        "created_at": datetime.now().replace(microsecond=0)
    }
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO tasks (id, text, created_at) VALUES (%s, %s, %s)",
        (task["id"], task["text"], task["created_at"])
    )
    conn.commit()
    cursor.close()
    conn.close()
    task["created_at"] = task["created_at"].isoformat()
    return jsonify(task), 201


@app.route("/api/tasks/<task_id>", methods=["PUT"])
def update_task(task_id):
    data = request.get_json()
    text = data.get("text", "").strip()
    if not text:
        return jsonify({"error": "Text is required"}), 400
    conn = get_db()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("UPDATE tasks SET text=%s WHERE id=%s", (text, task_id))
    conn.commit()
    if cursor.rowcount == 0:
        cursor.close()
        conn.close()
        return jsonify({"error": "Task not found"}), 404
    cursor.execute("SELECT id, text, created_at FROM tasks WHERE id=%s", (task_id,))
    task = cursor.fetchone()
    cursor.close()
    conn.close()
    task["created_at"] = task["created_at"].isoformat()
    return jsonify(task)


@app.route("/api/tasks/<task_id>", methods=["DELETE"])
def delete_task(task_id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tasks WHERE id=%s", (task_id,))
    conn.commit()
    if cursor.rowcount == 0:
        cursor.close()
        conn.close()
        return jsonify({"error": "Task not found"}), 404
    cursor.close()
    conn.close()
    return jsonify({"success": True})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
