# File: utils/Helper.py

from typing import Any
import json
from utils import IOHandler

class Helper:
    """
    This class provides static methods for loading and saving JSON files.
    """

    @staticmethod
    def loadJsonFile(path: str) -> Any:
        """
        This method loads a JSON file from the specified path.

        Args:
            path (str): The path to the JSON file.

        Returns:
            Any: The contents of the JSON file, or None if an error occurred.
        """
        try:
            with open(path, 'r') as file:
                return json.load(file)
        except Exception as e:
            IOHandler.printError(f"Error loading JSON file: {e}")
            return None
        
    @staticmethod
    def saveJsonFile(path: str, data: Any) -> None:
        """
        This method saves data to a JSON file at the specified path.

        Args:
            path (str): The path to the JSON file.
            data (Any): The data to save to the JSON file.

        Returns:
            None
        """
        try:
            with open(path, 'w') as file:
                json.dump(data, file, indent=4)
        except Exception as e:
            IOHandler.printError(f"Error saving JSON file: {e}")