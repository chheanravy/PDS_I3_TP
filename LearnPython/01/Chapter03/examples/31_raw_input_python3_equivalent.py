"""
Chapter 3, Section 3.15.2 — raw_input() and Python 3
Book page 74

raw_input() belongs to Python 2 and does not exist in Python 3.
In Python 3, input() provides the raw text string. Use int() or float()
to convert it when a numeric value is required.
"""

# input() returns a string in Python 3.
age_text = input("What is your age? ")
print("Before conversion:", age_text, "| type:", type(age_text))

# int() converts a numeric string to an integer.
age = int(age_text)
print("After conversion:", age, "| type:", type(age))

# Alternative: convert directly while receiving input.
height = float(input("Enter your height in metres: "))
print("Height plus 0.1 metre:", height + 0.1)
