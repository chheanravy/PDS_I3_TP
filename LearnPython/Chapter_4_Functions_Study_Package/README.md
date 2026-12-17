# Chapter 4 — Functions Study Package

## Source
Uploaded textbook: *Introduction to Computing & Problem Solving Using Python*.
Chapter 4: **Functions**, Sections 4.1–4.10, printed book pages 82–111.

## 1. Definitions
`definitions/Chapter_4_Definitions_English_Khmer.ipynb`
- English explanation first.
- Khmer explanation directly below.
- Covers definitions and concepts from sections 4.1–4.10.

## 2. Examples
- `examples/Chapter_4_Examples_Explained.ipynb`
- `examples/Chapter_4_Examples.py`
- 13 explained examples: type conversion/coercion, math, date/time, `dir()`, `help()`, composition, user-defined functions, argument types, function calls, `return`, recursion, lambda and script structure.

## 3. Exercises
- `exercises/Chapter_4_Exercises_Explained.ipynb`
- `exercises/Chapter_4_Exercises.py`
- All 9 programming programs from the end of Chapter 4: HCF, factors, ASCII value, number-system conversion, recursive Fibonacci, recursive sum, built-in-function menu, directory listing and recursive factorial.

## How to use
1. Extract the ZIP.
2. Open the folder in VS Code or JupyterLab.
3. Open each `.ipynb` with a Python 3 kernel and run cells in order.
4. Run the `.py` files from the terminal, for example:

```bash
python examples/Chapter_4_Examples.py
python exercises/Chapter_4_Exercises.py
```

The exercises `.py` file opens a menu so you can select one of the nine programs.

## Python 2 to Python 3 updates
The textbook contains older Python 2 examples. This package adapts them to Python 3:
- `print()` function syntax is used.
- `input()` is used instead of Python 2 `raw_input()`.
- Python 3 `oct()` uses the `0o` prefix.
- `/` performs true division.
- The directory-listing example uses a portable path instead of the book's fixed Linux directory.
- `ord()` returns a Unicode code point in Python 3; basic ASCII characters have values 0–127.

All `.py` files were syntax-checked, and notebook code cells were parsed before packaging.
