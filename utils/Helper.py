from typing import Any
import json

class Helper:
    @staticmethod
    def loadJsonFile(path: str) -> Any:
        try:
            with open(path, 'r') as file:
                return json.load(file)
        except Exception as e:
            print(f"Error loading JSON file: {e}")
            return None