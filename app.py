from classes import TaskList
from config import Setting

def main():
    task_list = TaskList()
    task_list.load_from_file(Setting.STORAGE_FILE)
    task_list.display_tasks()

if __name__ == "__main__":
    main()