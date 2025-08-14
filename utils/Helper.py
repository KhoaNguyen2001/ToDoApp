from typing import Any
import json
from utils import IOHandler

class Helper:
    @staticmethod
    def loadJsonFile(path: str) -> Any:
        try:
            with open(path, 'r') as file:
                return json.load(file)
        except Exception as e:
            IOHandler.printError(f"Error loading JSON file: {e}")
            return None
        
    @staticmethod
    def saveJsonFile(path: str, data: Any) -> None:
        try:
            with open(path, 'w') as file:
                json.dump(data, file, indent=4)
        except Exception as e:
            IOHandler.printError(f"Error saving JSON file: {e}")