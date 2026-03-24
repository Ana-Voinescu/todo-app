async function fetchTasks() {
  const res = await fetch("/api/tasks");
  const tasks = await res.json();
  renderTasks(tasks);
}

function renderTasks(tasks) {
  const list = document.getElementById("task-list");
  list.innerHTML = "";

  tasks.forEach((task) => {
    const li = document.createElement("li");

    const span = document.createElement("span");
    span.className = "task-text";
    span.textContent = task.text;

    const updateBtn = document.createElement("button");
    updateBtn.className = "btn-update";
    updateBtn.textContent = "Update";
    updateBtn.onclick = () => startEdit(task.id, task.text, li);

    const deleteBtn = document.createElement("button");
    deleteBtn.className = "btn-delete";
    deleteBtn.textContent = "Delete";
    deleteBtn.onclick = () => deleteTask(task.id);

    li.appendChild(span);
    li.appendChild(updateBtn);
    li.appendChild(deleteBtn);
    list.appendChild(li);
  });
}

async function addTask() {
  const input = document.getElementById("new-task-input");
  const text = input.value.trim();
  if (!text) return;

  await fetch("/api/tasks", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text }),
  });

  input.value = "";
  document.getElementById("add-row").classList.add("hidden");
  fetchTasks();
}

async function deleteTask(id) {
  await fetch(`/api/tasks/${id}`, { method: "DELETE" });
  fetchTasks();
}

function startEdit(id, currentText, li) {
  li.innerHTML = "";

  const input = document.createElement("input");
  input.className = "edit-input";
  input.value = currentText;

  const saveBtn = document.createElement("button");
  saveBtn.className = "btn-save";
  saveBtn.textContent = "Save";
  saveBtn.onclick = () => saveTask(id, input);

  const deleteBtn = document.createElement("button");
  deleteBtn.className = "btn-delete";
  deleteBtn.textContent = "Delete";
  deleteBtn.onclick = () => deleteTask(id);

  li.appendChild(input);
  li.appendChild(saveBtn);
  li.appendChild(deleteBtn);
  input.focus();
}

async function saveTask(id, input) {
  const text = input.value.trim();
  if (!text) return;

  await fetch(`/api/tasks/${id}`, {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text }),
  });

  fetchTasks();
}

// Event listeners
document.getElementById("add-btn").addEventListener("click", () => {
  const addRow = document.getElementById("add-row");
  addRow.classList.toggle("hidden");
  if (!addRow.classList.contains("hidden")) {
    document.getElementById("new-task-input").focus();
  }
});

document.getElementById("confirm-add-btn").addEventListener("click", addTask);

document.getElementById("new-task-input").addEventListener("keydown", (e) => {
  if (e.key === "Enter") addTask();
});

fetchTasks();
