from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import json
import uuid

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Task Model
class Task(BaseModel):
    title: str
    priority: str

# Load Tasks
def load_tasks():
    try:
        with open("task_manager/tasks.json", "r") as file:
            return json.load(file)
    except:
        return []

# Save Tasks
def save_tasks(tasks):
    with open("task_manager/tasks.json", "w") as file:
        json.dump(tasks, file, indent=4)

# Home Route
@app.get("/")
def home():
    return {"message": "Welcome Loki 🚀"}

# Get Tasks
@app.get("/tasks")
def get_tasks():
    return load_tasks()

# Add Task
@app.post("/add-task")
def add_task(task: Task):

    tasks = load_tasks()

    # Normalize Priority
    priority = task.priority.strip().lower()

    if priority == "high":
        formatted_priority = "High"

    elif priority == "medium":
        formatted_priority = "Medium"

    elif priority == "low":
        formatted_priority = "Low"

    else:
        formatted_priority = "Low"

    tasks.append({
        "id": str(uuid.uuid4()),
        "title": task.title.strip(),
        "priority": formatted_priority,
        "completed": False
    }) 

    save_tasks(tasks)

    return {
        "message": "Task added successfully!",
        "tasks": tasks
    }

# Delete Task
@app.delete("/delete-task/{task_id}")
def delete_task(task_id: str):

    tasks = load_tasks()

    tasks = [task for task in tasks if task["id"] != task_id]

    save_tasks(tasks)

    return {
        "message": "Task deleted successfully!",
        "tasks": tasks
    }

#Toggle Route
@app.put("/toggle-task/{task_id}")
def toggle_task(task_id: str):

    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = not task["completed"]

    save_tasks(tasks)

    return {
        "message": "Task updated!",
        "tasks": tasks
    }