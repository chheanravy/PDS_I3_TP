"""Chapter 5 — Exercises launcher.

Run this file from the study package root:
    python Chapter_5_Exercises.py

Choose one of the seven end-of-chapter programming exercises.
"""
from pathlib import Path
import runpy

EXERCISES_DIR = Path(__file__).resolve().parent / "exercises"

def main():
    files = sorted(EXERCISES_DIR.glob("*.py"))
    while True:
        print("\\nCHAPTER 5 — EXERCISES")
        for index, file in enumerate(files, start=1):
            print(f"{index:02d}. {file.name}")
        print("0. Exit")
        choice = input("Choose an exercise number: ").strip()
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
