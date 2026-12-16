"""
Chapter 3, Section 3.15.1 — input() Function
Book pages 73–74

In Python 3, input() always returns text (a string).
Convert the text to int or float when you need numeric calculations.
"""

name = input("What is your name? ")
print("Hello " + name + "!")

# Convert the age string to an integer before doing arithmetic.
age = int(input("Enter your age: "))
print("Next year you will be", age + 1)

# input() can also receive text that looks like a list, but it remains a string.
hobbies = input("Enter your hobbies separated by commas: ")
print("Your hobbies:", hobbies)
print("Type of hobbies input:", type(hobbies))
