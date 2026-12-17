#!/usr/bin/env python3
"""
Chapter 4.10 — Example Python Script: logme.py (textbook pp. 100–102).

Run from a terminal:
    python 25_logme_script.py

The script asks for a number and prints its base-10 logarithm.
"""
from math import log10

def main():
    """Read a number, calculate log10 and display the result."""
    print("Welcome, this script allows you to find log of a number!")
    try:
        number = float(input("Enter a positive number: "))
        if number <= 0:
            print("Error: enter a number greater than zero.")
            return
    except ValueError:
        print("Error: given input is not valid, please enter a number.")
        return

    result = log10(number)
    print("Log of {num} is {res}".format(num=number, res=result))
    print("Thank you!")

if __name__ == "__main__":
    main()
