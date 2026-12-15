"""
Chapter 3 — Exercise 3
Swap the values of two variables.
Run: python ex03_swap_two_values.py
"""

num1 = input("Enter the value of num1: ")
num2 = input("Enter the value of num2: ")

# Keep a copy of the first value, then exchange the two values.
temp = num1
num1 = num2
num2 = temp

print("After swapping:")
print("num1 =", num1)
print("num2 =", num2)
