from task import Task
from storage import save_tasks

task1 = Task("Learn Git", "High")
task2 = Task("Build Backend", "Medium")

tasks = [task1, task2]

save_tasks(tasks)

print("Tasks saved successfully!")