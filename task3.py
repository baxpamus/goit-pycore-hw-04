import sys
from pathlib import Path
from colorama import Fore, Style, init

init(autoreset=True)

def print_dir(path: Path, indent: int = 0):
    for item in sorted(path.iterdir()):
        if item.is_dir():
            print(" " * indent + Fore.BLUE + f"{item.name}/" + Style.RESET_ALL)
            print_dir(item, indent + 2)
        else:
            print(" " * indent + Fore.GREEN + item.name + Style.RESET_ALL)

def main():
    root = Path(sys.argv[1])
    print(Fore.BLUE + f"{root.name}/" + Style.RESET_ALL)
    print_dir(root, 2)

if __name__ == "__main__":
    main()