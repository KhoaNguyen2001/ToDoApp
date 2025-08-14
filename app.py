from classes import Task, TaskList
from config import Setting
import time

def displayTasks():
    task_list = TaskList()
    task_list.load_from_file(Setting.STORAGE_FILE)
    task_list.display_tasks()

def addTask():
    task = Task(
        title=input("Enter task title: "),
        description=input("Enter task description: ")
    )
    task_list = TaskList()
    task_list.load_from_file(Setting.STORAGE_FILE)
    task_list.add_task(task)
    task_list.save_to_file(Setting.STORAGE_FILE)
    print("Task added successfully.")

if __name__ == "__main__":
    while True:
        print("Menu\n1. Display Tasks\n2. Add Task\n3. Remove Task\n4. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            displayTasks()
        elif choice == "2":
            addTask()
        elif choice == "3":
            pass
        elif choice == "4":
            print("Exiting...")
            time.sleep(0.5)
            print("Exited successfully!")
            break
    print("Thank you for using the ToDo App!")
