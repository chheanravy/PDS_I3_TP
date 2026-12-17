"""Chapter 4 — Program 8: Print files in a directory (textbook p. 108)."""
import os

def print_directory(path):
    """Print all entries in the supplied directory."""
    if not os.path.isdir(path):
        raise NotADirectoryError("The directory does not exist: " + path)

    entries = os.listdir(path)
    for filename in entries:
        print(filename)

def main():
    # The textbook uses /var/python/sample/.
    # Enter a path on your computer, or press Enter to use the current directory.
    path = input("Enter directory path (Enter for current directory): ").strip()
    if not path:
        path = os.getcwd()
    print("Directory:", os.path.abspath(path))
    print_directory(path)

if __name__ == "__main__":
    main()
