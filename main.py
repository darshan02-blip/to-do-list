from cli import cli_mode
from gui import gui_mode

if __name__ == "__main__":
    print("Choose Mode:")
    print("1. CLI (Command Line)")
    print("2. GUI (Graphical Interface)")

    choice = input("Enter choice (1/2): ")

    if choice == "1":
        cli_mode()
    elif choice == "2":
        gui_mode()
    else:
        print("Invalid choice")
