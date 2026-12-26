
from pathlib import Path
from os import walk

class Viewer:
    def __init__(self, filepath):
        self.filepath = filepath
        self.path = Path(filepath)
        self.ignored = [".venv", ".git", "__pycache__"]
        print(f"Main-Directory: {filepath}")

    def getDirectorys(self, directory, indent="   "):
        entries = [
            entry for entry in directory.iterdir()
            if entry.name not in self.ignored
        ]

        for index, entry in enumerate(entries):
            is_last = index == len(entries) - 1

            # Define o símbolo de conexão
            connector = "└── " if is_last else "├── "

            print(indent + connector + entry.name)

            # Se for diretório, entra nele
            if entry.is_dir():
                extension = "    " if is_last else "│   "
                self.getDirectorys(entry, indent + extension)
