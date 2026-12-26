
from pathlib import Path

class Viewer:
    def __init__(self, filepath):
        self.filepath = filepath
        self.__path = Path(filepath)
        self.ignored = [".venv", ".git"]
        print(f"Main-Directory: {filepath}")

    def getDirectorys(self):
        for item in sorted(self.__path.rglob("*")):
            if any(part in self.ignored for part in item.parts):
                continue
            print(item.relative_to(self.__path))
