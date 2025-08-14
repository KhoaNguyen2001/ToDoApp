from utils.Helper import Helper
from .Task import Task
from utils import IOHandler

class TaskList:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def remove_task(self, task):
        self.tasks.remove(task)

    def get_tasks(self):
        return self.tasks

    def load_from_file(self, filepath: str) -> None:
        try:
            data = Helper.loadJsonFile(filepath).get('tasks', [])
            if data:
                for item in data:
                    task = Task(title=item['title'], description=item['description'], completed=item.get('completed', False))
                    self.add_task(task)
        except Exception as e:
            IOHandler.printError(f"Error loading tasks from file: {e}")

    def display_tasks(self):
        for task in self.tasks:
            task.display()
    
    def save_to_file(self, filepath: str) -> None:
        try:
            data = {'tasks': [task.to_dict() for task in self.tasks]}
            Helper.saveJsonFile(filepath, data)
        except Exception as e:
            IOHandler.printError(f"Error saving tasks to file: {e}")

    def remove_task(self, index: int) -> None:
        try:
            if 0 <= index < len(self.tasks):
                del self.tasks[index]
        except Exception as e:
            IOHandler.printError(f"Error removing task: {e}")
