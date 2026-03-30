import os
import unittest
import mysql.connector
from dotenv import load_dotenv
import server

load_dotenv()

TEST_DB = "todo_app_test"


class TestTaskAPI(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        conn = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD")
        )
        cursor = conn.cursor()
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {TEST_DB}")
        conn.commit()
        cursor.close()
        conn.close()
        server.DB_CONFIG = {**server.DB_CONFIG, "database": TEST_DB}

    @classmethod
    def tearDownClass(cls):
        conn = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD")
        )
        cursor = conn.cursor()
        cursor.execute(f"DROP DATABASE IF EXISTS {TEST_DB}")
        conn.commit()
        cursor.close()
        conn.close()

    def setUp(self):
        conn = mysql.connector.connect(**server.DB_CONFIG)
        cursor = conn.cursor()
        cursor.execute("DROP TABLE IF EXISTS tasks")
        cursor.execute(
            "CREATE TABLE tasks ("
            "id VARCHAR(8) PRIMARY KEY, "
            "text TEXT NOT NULL, "
            "created_at DATETIME NOT NULL)"
        )
        conn.commit()
        cursor.close()
        conn.close()
        self.client = server.app.test_client()

    def tearDown(self):
        conn = mysql.connector.connect(**server.DB_CONFIG)
        cursor = conn.cursor()
        cursor.execute("DROP TABLE IF EXISTS tasks")
        conn.commit()
        cursor.close()
        conn.close()

    def test_get_tasks_empty(self):
        res = self.client.get("/api/tasks")
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.get_json(), [])

    def test_add_task(self):
        res = self.client.post(
            "/api/tasks",
            json={"text": "Buy milk"}
        )
        self.assertEqual(res.status_code, 201)
        data = res.get_json()
        self.assertEqual(data["text"], "Buy milk")
        self.assertIn("id", data)
        self.assertIn("created_at", data)

    def test_add_task_empty_text(self):
        res = self.client.post("/api/tasks", json={"text": ""})
        self.assertEqual(res.status_code, 400)
        self.assertIn("error", res.get_json())

    def test_get_tasks_after_add(self):
        self.client.post("/api/tasks", json={"text": "Task 1"})
        res = self.client.get("/api/tasks")
        self.assertEqual(len(res.get_json()), 1)

    def test_update_task(self):
        add_res = self.client.post("/api/tasks", json={"text": "Old text"})
        task_id = add_res.get_json()["id"]

        update_res = self.client.put(
            f"/api/tasks/{task_id}",
            json={"text": "New text"}
        )
        self.assertEqual(update_res.status_code, 200)
        self.assertEqual(update_res.get_json()["text"], "New text")

    def test_update_task_not_found(self):
        res = self.client.put("/api/tasks/nonexistent", json={"text": "x"})
        self.assertEqual(res.status_code, 404)

    def test_delete_task(self):
        add_res = self.client.post("/api/tasks", json={"text": "To delete"})
        task_id = add_res.get_json()["id"]

        self.client.delete(f"/api/tasks/{task_id}")

        tasks = self.client.get("/api/tasks").get_json()
        self.assertEqual(tasks, [])

    def test_delete_task_not_found(self):
        res = self.client.delete("/api/tasks/nonexistent")
        self.assertEqual(res.status_code, 404)


if __name__ == "__main__":
    unittest.main()
