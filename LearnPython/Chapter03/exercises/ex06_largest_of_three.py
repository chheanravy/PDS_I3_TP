"""
Chapter 3 — Exercise 6
Find the largest among three numbers.
Run: python ex06_largest_of_three.py
"""

first = float(input("Enter the first number: "))
second = float(input("Enter the second number: "))
third = float(input("Enter the third number: "))

largest = first

if second > largest:
    largest = second

if third > largest:
    largest = third

print(f"The largest number is {largest:g}.")
