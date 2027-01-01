# Chapter 6 — Tuples and Dictionaries Study Package

Based on Chapter 6 of *Introduction to Computing & Problem Solving using Python*.
The chapter begins at printed page 148 and ends at printed page 179.

## Folder structure

```text
Chapter_6_Tuples_and_Dictionaries_Study_Package/
│
├── definitions/
│   └── Chapter_6_Definitions_English_Khmer.ipynb
│
├── examples/
│   ├── 01_tuple_creation.py
│   ├── ...
│   ├── 36_dictionary_comprehension_squares.py
│   ├── Chapter_6_Examples_Explained.ipynb
│   └── Chapter_6_Examples.py
│
├── exercises/
│   ├── 01_dictionary_number_squares.py
│   ├── 02_dictionary_cubes_1_to_4.py
│   ├── 03_split_tuple_into_two_halves.py
│   ├── 04_filter_even_numbers_tuple.py
│   ├── 05_tuple_of_cubes_1_to_15.py
│   ├── 06_demonstrate_tuple_functions_operations.py
│   ├── 07_demonstrate_dictionary_functions_operations.py
│   ├── Chapter_6_Exercises_Explained.ipynb
│   └── Chapter_6_Exercises.py
│
├── Chapter_6_Examples.py
├── Chapter_6_Exercises.py
└── README.md
```

## Run in VS Code

Open this folder in VS Code. Select an individual `.py` file and click **Run Python File**.

Or use the launchers from the package root:

```bash
python Chapter_6_Examples.py
python Chapter_6_Exercises.py
```

## Open the notebooks

- `definitions/Chapter_6_Definitions_English_Khmer.ipynb`
- `examples/Chapter_6_Examples_Explained.ipynb`
- `exercises/Chapter_6_Exercises_Explained.ipynb`

Explanations are written in English first, with Khmer directly below.

## Source coverage

- Section 6.1 Tuples (printed pp. 148–158)
- Section 6.2 Dictionaries (printed pp. 159–166)
- Always Remember and Key Terms (printed pp. 166–168)
- All seven end-of-chapter programs (printed pp. 168–174)
- The source's multiple-choice and short-question sections are on printed pp. 174–179.

## Python 3 compatibility

The textbook examples are written for Python 2. This package uses Python 3 so the programs run in current Python environments.

Important adaptations:
- `print()` uses Python 3 syntax.
- `cmp()` has been removed. A small comparison helper is used only to demonstrate the old tuple comparison idea; dictionary ordering is not a built-in Python 3 operation.
- `has_key()` has been removed. Use `key in dictionary`.
- `zip()` returns an iterator; use `list(zip(...))` to display the paired values as a list.
- `dict.keys()`, `dict.values()`, and `dict.items()` return view objects; use `list()` for list-style output.
- Dictionaries preserve insertion order in modern Python, unlike the older textbook's description of them as unordered.
- In modern Python, `dict.popitem()` removes the most recently inserted pair.
- Tuple immutability does not prevent mutation of a mutable object stored inside the tuple.
- The textbook's dictionary demonstration includes some inconsistent or erroneous lines. The package demonstrates the intended methods in a corrected, runnable Python 3 program.

The package follows the textbook's topics and terminology while marking Python 3 differences explicitly.
