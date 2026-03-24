# TODO List App

A simple local TODO list app built with Python (Flask) on the backend and vanilla HTML/CSS/JavaScript on the frontend. No external database — tasks are stored in a plain JSON file.

---

## Features

- View all tasks on the main page
- Add a new task via the `+` button
- Update a task inline with the **Update** button
- Delete a task with the **Delete** button
- Changes persist across page reloads (stored in `data/tasks.json`)

---

## Project Structure

```
todo-app/
├── data/
│   └── tasks.json        # flat-file database
├── templates/
│   └── index.html        # main HTML page
├── static/
│   ├── style.css         # styling
│   └── app.js            # frontend logic
├── server.py             # Flask REST API
└── test_server.py        # unit tests
```

---

## Tech Stack

| Layer    | Technology                        |
|----------|-----------------------------------|
| Backend  | Python 3 + Flask                  |
| Storage  | JSON file (`data/tasks.json`)     |
| Frontend | HTML + CSS + vanilla JavaScript   |
| Tests    | Python `unittest` + Flask test client |

---

## Setup & Run

### 1. Install dependencies

```bash
pip install flask
```

### 2. Start the server

```bash
python server.py
```

### 3. Open in browser

```
http://localhost:5000
```

---

## API Endpoints

| Method   | Route                  | Description              |
|----------|------------------------|--------------------------|
| `GET`    | `/api/tasks`           | Get all tasks            |
| `POST`   | `/api/tasks`           | Add a new task           |
| `PUT`    | `/api/tasks/<id>`      | Update a task by ID      |
| `DELETE` | `/api/tasks/<id>`      | Delete a task by ID      |

### Task object shape

```json
{
  "id": "a1b2c3d4",
  "text": "Buy groceries",
  "created_at": "2026-03-24T10:00:00"
}
```

---

## Running Tests

```bash
python -m unittest test_server.py -v
```

Tests use a temporary `data/test_tasks.json` file and clean up after themselves — the real `tasks.json` is never touched.

### What is tested

- `GET /api/tasks` returns empty list on fresh store
- `POST /api/tasks` creates a task with correct fields
- `POST /api/tasks` with empty text returns `400`
- `GET /api/tasks` returns correct count after adding
- `PUT /api/tasks/<id>` updates task text
- `PUT /api/tasks/<id>` with unknown id returns `404`
- `DELETE /api/tasks/<id>` removes the task
- `DELETE /api/tasks/<id>` with unknown id returns `404`
