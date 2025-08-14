# File: classes/Task.py

class Task:
    """
    This class represents a task with a title, description, and completion status.
    """
    
    def __init__(self, title, description, completed=False):
        """
        This method initializes a new task with the given title, description, and completion status.

        Args:
            title (str): The title of the task.
            description (str): The description of the task.
            completed (bool): The completion status of the task.

        Return:
            None
        """
        
        self.title = title
        self.description = description
        self.completed = completed

    def mark_completed(self):
        """
        This method marks the task as completed.

        Args:
            None

        Returns:
            None
        """
        
        self.completed = True

    def display(self):
        """
        This method displays the task details.

        Args:
            None

        Returns:
            None
        """
        print(f"Title: {self.title} - Description: {self.description} - Completed: {self.completed}")

    def to_dict(self):
        """
        This method converts the task details into a dictionary format.

        Args:
            None

        Returns:
            None
        """

        return {
            'title': self.title,
            'description': self.description,
            'completed': self.completed
        }