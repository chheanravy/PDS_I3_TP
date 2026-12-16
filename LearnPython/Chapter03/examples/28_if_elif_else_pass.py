"""
Chapter 3, Sections 3.13.3–3.13.5 — if, elif, else, conditional execution
Book pages 69–71

Conditional statements choose which block of code should run.
Python uses indentation to define each block.
"""

value = 100

if value == 100:
    print("Value of expression is 100")
else:
    print("Value is not 100")

# elif checks another condition if the previous if condition was False.
mark = 82

if mark >= 90:
    print("Grade A")
elif mark >= 80:
    print("Grade B")
elif mark >= 70:
    print("Grade C")
else:
    print("Needs more practice")

# pass is a placeholder statement that does nothing.
if True:
    pass  # The block is syntactically valid but performs no action.
