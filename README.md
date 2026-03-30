# TODO List App

A simple local TODO list app built with Python (Flask) on the backend and vanilla HTML/CSS/JavaScript on the frontend. Tasks are persisted in a local MySQL database.

---

## Features

- View all tasks on the main page
- Add a new task via the `+` button
- Update a task inline with the **Update** button
- Delete a task with the **Delete** button
- Changes persist across page reloads (stored in MySQL)

---

## Project Structure

```
todo-app/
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

| Layer    | Technology                            |
|----------|---------------------------------------|
| Backend  | Python 3 + Flask                      |
| Storage  | MySQL 8 (local)                       |
| Frontend | HTML + CSS + vanilla JavaScript       |
| Tests    | Python `unittest` + Flask test client |

---

## Setup & Run

### 1. Install dependencies

```bash
pip install flask mysql-connector-python
```

### 2. Set up your credentials

Copy the example env file and fill in your own MySQL password:

```bash
cp .env.example .env
```

Then open `.env` and set your values:

```
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password_here
DB_NAME=todo_app
```

> `.env` is gitignored — your password never gets pushed to GitHub.

### 3. Set up MySQL

Create the database and table in MySQL:

```sql
CREATE DATABASE IF NOT EXISTS todo_app;
USE todo_app;
CREATE TABLE IF NOT EXISTS tasks (
  id VARCHAR(8) PRIMARY KEY,
  text TEXT NOT NULL,
  created_at DATETIME NOT NULL
);
```

### 4. Start the server

```bash
python server.py
```

### 5. Open in browser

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

Tests run against a dedicated `todo_app_test` MySQL database that is created before the suite and dropped after. The real `todo_app` database is never touched.

### What is tested

- `GET /api/tasks` returns empty list on fresh store
- `POST /api/tasks` creates a task with correct fields
- `POST /api/tasks` with empty text returns `400`
- `GET /api/tasks` returns correct count after adding
- `PUT /api/tasks/<id>` updates task text
- `PUT /api/tasks/<id>` with unknown id returns `404`
- `DELETE /api/tasks/<id>` removes the task
- `DELETE /api/tasks/<id>` with unknown id returns `404`
