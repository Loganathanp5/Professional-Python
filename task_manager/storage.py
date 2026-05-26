import json

def save_tasks(tasks):
    data = []

    for task in tasks:
        data.append({
            "title": task.title,
            "priority": task.priority,
            "completed": task.completed
        })

    with open("task_manager/tasks.json", "w") as file:
        json.dump(data, file, indent=4)