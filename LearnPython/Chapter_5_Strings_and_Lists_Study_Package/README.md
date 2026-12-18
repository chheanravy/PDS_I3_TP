# Chapter 5 — Strings and Lists Study Package

Based on Chapter 5 of the uploaded *Introduction to Computing & Problem Solving using Python* textbook.
Chapter 5 starts at printed page 112 and ends at printed page 147.

## Folder structure

```text
Chapter_5_Strings_and_Lists_Study_Package/
│
├── definitions/
│   └── Chapter_5_Definitions_English_Khmer.ipynb
│
├── examples/
│   ├── 01_string_creation.py
│   ├── ...
│   ├── 42_list_comparison_python3.py
│   ├── Chapter_5_Examples_Explained.ipynb
│   └── Chapter_5_Examples.py
│
├── exercises/
│   ├── 01_duplicate_characters.py
│   ├── 02_palindrome_check.py
│   ├── 03_remove_punctuation.py
│   ├── 04_transpose_matrix.py
│   ├── 05_add_two_matrices.py
│   ├── 06_demonstrate_string_functions.py
│   ├── 07_demonstrate_list_functions.py
│   ├── Chapter_5_Exercises_Explained.ipynb
│   └── Chapter_5_Exercises.py
│
├── Chapter_5_Examples.py
├── Chapter_5_Exercises.py
└── README.md
```

## Run in VS Code

Open this folder in VS Code. Select a `.py` file and press Run Python File.

You can also use the launchers from the package root:

```bash
python Chapter_5_Examples.py
python Chapter_5_Exercises.py
```

## Notebooks

Open the `.ipynb` files in VS Code or Jupyter Notebook:
- `definitions/Chapter_5_Definitions_English_Khmer.ipynb`
- `examples/Chapter_5_Examples_Explained.ipynb`
- `exercises/Chapter_5_Exercises_Explained.ipynb`

Each explanation uses English first and Khmer below.

## Source coverage

- Section 5.1 Strings (printed textbook pp. 112–123)
- Section 5.2 Lists (printed textbook pp. 124–132)
- Always Remember and Key Terms (pp. 132–133)
- All seven end-of-chapter programming problems (pp. 134–141)

## Python 3 compatibility notes

The textbook notes that its examples use Python 2. This package uses Python 3 so that the programs run in a current Python environment.

Important adaptations:
- `print()` and `input()` use Python 3 syntax.
- The Python 2 `cmp()` function is replaced with a small comparison helper in the demonstration.
- The Python 2 expression `str(reversed(text))` is replaced by `text[::-1]` for palindrome checking.
- Mixed `str` and `int` values cannot be ordered with `max()` or `min()` in Python 3, so homogeneous examples are used.
- `list.sort()` in Python 3 does not accept the old comparison-function argument.
- A slice such as `text[4:0]` is empty when using the default positive step. The notebook points out this source inconsistency.
- The old example `del list(1)` is corrected to `del list[1]`.

All individual `.py` files are syntax-checked. Selected functions are tested after packaging.
