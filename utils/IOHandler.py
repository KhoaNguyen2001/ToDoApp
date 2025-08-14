from enums import Color

class IOHandler:
    @staticmethod
    def printWithColor(message: str, color: Color = Color.RESET):
        print(f"{color}{message}{Color.RESET}")

    @staticmethod
    def printError(message: str):
        IOHandler.printWithColor(message, Color.RED)

    @staticmethod
    def printSuccess(message: str):
        IOHandler.printWithColor(message, Color.GREEN)

    @staticmethod
    def printWarning(message: str):
        IOHandler.printWithColor(message, Color.YELLOW)
