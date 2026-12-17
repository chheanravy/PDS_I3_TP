"""
Chapter 4 — All Textbook Examples, explained
Source: Introduction to Computing & Problem Solving Using Python, Sections 4.2–4.10.
Run this file to see the examples in order. Each section has comments explaining the code.
"""
import math
import time
import calendar
import inspect
from datetime import date

def run_examples():
    print("\nEXAMPLE 1: TYPE CONVERSION")
    print(int(5.5))       # Convert float to int; decimal part is truncated.
    print(float(45))      # Convert int to float.
    print(str(67))        # Convert number to text.

    print("\nEXAMPLE 2: TYPE COERCION")
    minutes = 59
    print(minutes / 60.0) # Mixed numeric calculation gives a float.
    print(59 // 60)       # Floor division in Python 3.

    print("\nEXAMPLE 3: MATH MODULE")
    print(10 * math.log10(18.0))
    print(math.sin(2.5))  # Angle is in radians.
    print(math.cos(math.radians(45)))

    print("\nEXAMPLE 4: DATE, TIME AND CALENDAR")
    now = time.localtime(time.time())
    print(time.asctime(now))
    print(calendar.month(2015, 10))
    print(date.today())

    print("\nEXAMPLE 5: dir() AND help()")
    print(dir(math))      # Lists names available in the math module.
    print(inspect.getdoc(math.sin))
    # For full interactive help, run help(math.sin) in a Python console.

    print("\nEXAMPLE 6: FUNCTION COMPOSITION")
    print(math.sin(0.5 + math.pi / 4))
    print(math.exp(math.log(10.0)))

    print("\nEXAMPLE 7: USER-DEFINED FUNCTIONS")
    def print_lines():
        """Display two greeting lines."""
        print("Hello Python!!")
        print("Welcome to Python Programming!!")
    def new_print():
        print_lines()     # A function can call another function.
        print_lines()
    print_lines()
    new_print()

    print("\nEXAMPLE 8: ARGUMENT TYPES")
    def required(text):
        print(text)
    required("Required/positional argument")

    def info(name, age):
        print("Name:", name, "Age:", age)
    info(age=15, name="John")  # Keyword arguments can be reordered.

    def info_default(name, age=35):
        print("Name:", name, "Age:", age)
    info_default("John")       # Uses default age.
    info_default("John", 20)   # Supplied value overrides default.

    def many(first, *args):
        print("First:", first, "Extra:", args)
    many(90, 60, 40)           # *args collects extra positional arguments.

    print("\nEXAMPLE 9: FUNCTION CALL AND RETURN")
    def multiply(a, b):
        return a * b
    answer = multiply(4, 3)
    print(answer)

    print("\nEXAMPLE 10: RETURN AND NONE")
    def display_message():
        print("This function has no explicit return.")
    result = display_message()
    print("Default return value:", result)  # None

    print("\nEXAMPLE 11: RECURSION")
    def factorial(n):
        if n < 0:
            raise ValueError("Use a non-negative integer.")
        if n <= 1:            # Base case.
            return 1
        return n * factorial(n - 1)  # Recursive case.
    print("4! =", factorial(4))

    print("\nEXAMPLE 12: LAMBDA")
    multiply_lambda = lambda a, b: a * b
    print(multiply_lambda(20, 40))

    print("\nEXAMPLE 13: SCRIPT STRUCTURE")
    def calculate_log10(number):
        """Return the base-10 logarithm."""
        if number <= 0:
            raise ValueError("Number must be positive.")
        return math.log10(number)
    def main():
        print("Log of 100 =", calculate_log10(100))
    if __name__ == "__main__":
        main()

if __name__ == "__main__":
    run_examples()
