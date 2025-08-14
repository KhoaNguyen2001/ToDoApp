# File: utils/IOHandler.py

from enums import Color

class IOHandler:
    """
    This class handles input and output operations, including printing messages
    with different colors.
    """
    
    @staticmethod
    def printWithColor(message: str, color: Color = Color.RESET):
        """
        This method prints a message to the console with the specified color.

        Args:
            message (str): The message to print.
            color (Color, optional): The color to print the message in. Defaults to Color.RESET.

        Returns:
            None
        """

        print(f"{color}{message}{Color.RESET}")

    @staticmethod
    def printError(message: str):
        """
        This method prints an error message to the console in red.

        Args:
            message (str): The error message to print.

        Returns:
            None
        """
        IOHandler.printWithColor(message, Color.RED)

    @staticmethod
    def printSuccess(message: str):
        """
        This method prints a success message to the console in green.

        Args:
            message (str): The success message to print.

        Returns:
            None
        """
        IOHandler.printWithColor(message, Color.GREEN)

    @staticmethod
    def printWarning(message: str):
        """
        This method prints a warning message to the console in yellow.

        Args:
            message (str): The warning message to print.

        Returns:
            None
        """
        IOHandler.printWithColor(message, Color.YELLOW)
