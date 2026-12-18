"""Chapter 5 — Examples launcher.

Run this file from the study package root:
    python Chapter_5_Examples.py

Choose an individual example to execute.
"""
from pathlib import Path
import runpy

EXAMPLES_DIR = Path(__file__).resolve().parent / "examples"

def main():
    files = sorted(EXAMPLES_DIR.glob("*.py"))
    while True:
        print("\\nCHAPTER 5 — EXAMPLES")
        for index, file in enumerate(files, start=1):
            print(f"{index:02d}. {file.name}")
        print("0. Exit")
        choice = input("Choose an example number: ").strip()
        if choice == "0":
            break
        try:
            selected = files[int(choice) - 1]
        except (ValueError, IndexError):
            print("Invalid choice.")
            continue
        print(f"\\n--- Running {selected.name} ---\\n")
        runpy.run_path(str(selected), run_name="__main__")

if __name__ == "__main__":
    main()
