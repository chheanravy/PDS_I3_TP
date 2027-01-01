"""
Chapter 4 — All 9 end-of-chapter programming exercises
Source: Introduction to Computing & Problem Solving Using Python, printed pp. 104–109.
Each function contains comments explaining the main steps. Choose an exercise from the menu.
"""
import math
import os
from datetime import date

def hcf(a, b):
    # The textbook method tests all possible divisors up to the smaller number.
    if a <= 0 or b <= 0:
        raise ValueError("Enter positive integers.")
    highest = 1
    for candidate in range(1, min(a, b) + 1):
        if a % candidate == 0 and b % candidate == 0:
            highest = candidate
    return highest

def factors(n):
    # A factor divides n exactly, so the remainder is zero.
    if n <= 0:
        raise ValueError("Enter a positive integer.")
    return [candidate for candidate in range(1, n + 1) if n % candidate == 0]

def ascii_value(character):
    # ord() returns the Unicode code point; basic ASCII is 0 through 127.
    if len(character) != 1:
        raise ValueError("Enter exactly one character.")
    value = ord(character)
    if value > 127:
        print("Note: this character is outside the basic ASCII range.")
    return value

def convert_number(number):
    # These built-ins convert an integer to string representations.
    print(bin(number), "binary equivalent")
    print(oct(number), "octal equivalent")
    print(hex(number), "hexadecimal equivalent")

def fibonacci(index):
    # Base cases stop recursion; recursive case adds the previous two terms.
    if index < 0:
        raise ValueError("Index must not be negative.")
    if index <= 1:
        return index
    return fibonacci(index - 1) + fibonacci(index - 2)

def fibonacci_sequence(terms):
    if terms < 0:
        raise ValueError("Terms must not be negative.")
    return [fibonacci(i) for i in range(terms)]

def sum_rec(n):
    # Sum n natural numbers by reducing the problem to n-1.
    if n < 0:
        raise ValueError("Enter a non-negative integer.")
    if n <= 1:
        return n
    return n + sum_rec(n - 1)

def builtin_menu():
    # This menu demonstrates conversions, math functions and date/time.
    while True:
        print("\n1) Conversion  2) Integer to float  3) Math  4) Date/time  5) Quit")
        choice = input("Choose 1-5: ").strip()
        if choice == "1":
            n = int(input("Enter an integer: "))
            print(bin(n), "binary")
            print(oct(n), "octal")
            print(hex(n), "hexadecimal")
        elif choice == "2":
            n = int(input("Enter an integer: "))
            print("Float value:", float(n))
        elif choice == "3":
            x = float(input("Enter a decimal number: "))
            print("Floor:", math.floor(x), "Round:", round(x), "Ceiling:", math.ceil(x))
            n = int(input("Enter a non-negative integer: "))
            if n < 0:
                print("Square root requires a non-negative value.")
            else:
                print("Absolute value:", abs(n), "Square root:", math.sqrt(n))
        elif choice == "4":
            today = date.today()
            print("Date:", today, "| ctime:", today.ctime())
            print("Ordinal:", today.toordinal())
            print("Year:", today.year, "Month:", today.month, "Day:", today.day)
        elif choice == "5":
            print("Thank you!")
            break
        else:
            print("Invalid choice.")

def list_directory(path="."):
    # The textbook uses a fixed Linux path; "." is portable current directory.
    if not os.path.isdir(path):
        raise NotADirectoryError(path)
    print("Directory:", os.path.abspath(path))
    for entry in sorted(os.listdir(path)):
        print(entry)

def factorial(n):
    # Factorial recursion: base case 0! = 1 and 1! = 1.
    if n < 0:
        raise ValueError("Factorial is not defined for negative integers.")
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def run_exercise(choice):
    if choice == "1":
        a = int(input("First positive integer: "))
        b = int(input("Second positive integer: "))
        print("HCF =", hcf(a, b))
    elif choice == "2":
        n = int(input("Positive integer: "))
        print("Factors:", factors(n))
    elif choice == "3":
        ch = input("Enter exactly one character: ")
        print("ASCII/code value:", ascii_value(ch))
    elif choice == "4":
        convert_number(int(input("Enter a decimal integer: ")))
    elif choice == "5":
        terms = int(input("How many Fibonacci terms? "))
        print(*fibonacci_sequence(terms), sep=", ")
    elif choice == "6":
        n = int(input("Enter a non-negative integer: "))
        print("Sum =", sum_rec(n))
    elif choice == "7":
        builtin_menu()
    elif choice == "8":
        path = input("Directory path (Enter for current directory): ").strip() or "."
        list_directory(path)
    elif choice == "9":
        n = int(input("Enter a non-negative integer: "))
        print(f"Factorial of {n} is {factorial(n)}")
    else:
        print("Choose a number from 1 to 9.")

def main():
    while True:
        print("\nCHAPTER 4 — FUNCTIONS: PROGRAMMING EXERCISES")
        print("1 HCF | 2 Factors | 3 ASCII | 4 Binary/Octal/Hex")
        print("5 Fibonacci recursion | 6 Sum recursion | 7 Built-in menu")
        print("8 Current directory | 9 Factorial recursion | 0 Exit")
        choice = input("Select an exercise: ").strip()
        if choice == "0":
            print("Good study!")
            break
        try:
            run_exercise(choice)
        except (ValueError, NotADirectoryError) as error:
            print("Input error:", error)

if __name__ == "__main__":
    main()
