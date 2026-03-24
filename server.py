import json
import uuid
from datetime import datetime
from flask import Flask, jsonify, request, render_template

app = Flask(__name__)
DATA_FILE = "data/tasks.json"


def read_tasks():
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def write_tasks(tasks):
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/tasks", methods=["GET"])
def get_tasks():
    return jsonify(read_tasks())


@app.route("/api/tasks", methods=["POST"])
def add_task():
    data = request.get_json()
    text = data.get("text", "").strip()
    if not text:
        return jsonify({"error": "Text is required"}), 400
    tasks = read_tasks()
    task = {
        "id": str(uuid.uuid4())[:8],
        "text": text,
        "created_at": datetime.now().isoformat()
    }
    tasks.append(task)
    write_tasks(tasks)
    return jsonify(task), 201


@app.route("/api/tasks/<task_id>", methods=["PUT"])
def update_task(task_id):
    data = request.get_json()
    text = data.get("text", "").strip()
    if not text:
        return jsonify({"error": "Text is required"}), 400
    tasks = read_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["text"] = text
            write_tasks(tasks)
            return jsonify(task)
    return jsonify({"error": "Task not found"}), 404


@app.route("/api/tasks/<task_id>", methods=["DELETE"])
def delete_task(task_id):
    tasks = read_tasks()
    updated = [t for t in tasks if t["id"] != task_id]
    if len(updated) == len(tasks):
        return jsonify({"error": "Task not found"}), 404
    write_tasks(updated)
    return jsonify({"success": True})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
