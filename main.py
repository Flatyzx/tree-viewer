from sys import argv
from core import Viewer
from os import getcwd

if __name__ == "__main__":
    use_path = ""
    if len(argv) == 2: use_path = getcwd()
    elif len(argv) > 2: use_path = argv[2]

    view = Viewer(use_path)
    view.getDirectorys(view.path)