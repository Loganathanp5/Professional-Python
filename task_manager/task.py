class Task:
    def __init__(self, title, priority):
        self.title = title
        self.priority = priority
        self.completed = False

    def mark_complete(self):
        self.completed = True

    def display(self):
        print(f"Task: {self.title}")
        print(f"Priority: {self.priority}")
        print(f"Completed: {self.completed}")