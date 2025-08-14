from classes import Task, TaskList
from config import Setting
import time
from utils import IOHandler

def displayTasks(task_list):
    task_list.display_tasks()

def addTask(task_list):
    task = Task(
        title=input("Enter task title: "),
        description=input("Enter task description: ")
    )
    task_list.add_task(task)
    task_list.save_to_file(Setting.STORAGE_FILE)
    IOHandler.printSuccess("Task added successfully.")

def removeTask(task_list):
    task_list.display_tasks()
    task_index = int(input("Enter the task number to remove: ")) - 1
    task_list.remove_task(task_index)
    task_list.save_to_file(Setting.STORAGE_FILE)
    IOHandler.printSuccess("Task removed successfully.")

if __name__ == "__main__":
    task_list = TaskList()
    task_list.load_from_file(Setting.STORAGE_FILE)

    while True:
        print("Menu\n1. Display Tasks\n2. Add Task\n3. Remove Task\n4. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            displayTasks(task_list=task_list)
        elif choice == "2":
            addTask(task_list=task_list)
        elif choice == "3":
            removeTask(task_list=task_list)
        elif choice == "4":
            IOHandler.printWarning("Exiting...")
            time.sleep(0.5)
            IOHandler.printSuccess("Exited successfully!")
            break

    IOHandler.printSuccess("Thank you for using the ToDo App!")
